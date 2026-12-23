# dlcaio/gotoshigoto-job-parser

## Resumen

Gotoshigoto job parser es un adaptador LoRA de extracción de información sobre el modelo base Qwen3-4B-Instruct-2507 (en su variante cuantizada a 4 bits de mlx-community), desarrollado por el usuario dlcaio. Su propósito es leer descripciones de empleo en inglés y japonés publicadas por empresas y proponer afirmaciones estructuradas (restricciones de residencia, patrocinio de visado, requisitos de idioma, salario, experiencia, modalidad de trabajo) que una persona debe revisar, manteniendo siempre la línea exacta del texto fuente como evidencia.

El modelo no es un generador de texto al uso: combina un checkpoint de 13.851.178 parámetros entrenados (matrices LoRA de rango 32 en las capas 24-35 de Qwen3-4B más una proyección compartida y nueve cabezas clasificadoras) con un decodificador basado en reglas que verifica contradicciones y evidencia explícita. Está diseñado para ejecutarse en CPU con NumPy, sin GPU, y con inferencia completamente offline tras la descarga inicial.

Su relevancia radica en el enfoque: en lugar de confiar en un LLM generativo para extraer requisitos legales de ofertas de empleo (con el riesgo de alucinación que ello implica), utiliza un clasificador por línea con citas verificables y un decodificador determinista, orientado explícitamente a la revisión humana y no a la toma de decisiones automáticas sobre candidatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre Qwen3-4B-Instruct-2507, más proyección compartida y 9 cabezas clasificadoras; decodificador basado en reglas |
| Parámetros totales | 13.851.178 parámetros entrenados en 118 tensores (checkpoint de 55.416.952 bytes) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 6.144 tokens por lote (límite del worker); 300 líneas por oferta, 1.000 caracteres por línea, 80 ofertas por petición |
| Tipos de cuantización | Backbone base en 4 bits (MLX); inferencia en CPU con aritmética FP32 y redondeo BF16 en pasos intermedios |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (lector propio incluido; no compatible con pipelines estándar de text-generation ni PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica matrices LoRA de rango 32 sobre las proyecciones query, value, attention output y MLP down de las capas 24 a 35 del backbone Qwen3-4B-Instruct-2507. Sobre la representación resultante se añade una proyección compartida y nueve cabezas de clasificación que cubren: inglés, japonés, modalidad de trabajo, solicitudes desde el extranjero, patrocinio de visado, habilidades, años de experiencia, rangos salariales en yenes y otras cualificaciones. El clasificador combina el estado de salto de línea final de cada línea con su estado oculto medio; la atención es causal, por lo que una excepción posterior en el texto puede no ser capturada.

El entrenamiento se realizó en una RTX 5090 con tres pasadas sobre 2.000 ofertas de 263 empleadores. Cada campo recibió el mismo peso en el objetivo principal, y la mitad del peso se asignó a ejemplos desconocidos, incluidos casos con menciones engañosas. El ejercicio de elegibilidad separado incluyó 68 citas de entrenamiento distintas, 88 extractos adicionales revisados por máquina y 112 casos redactados manualmente. Se usaron 60 ofertas de validación para elegir umbrales y checkpoint, y la evaluación final cubrió 200 ofertas adicionales de 64 empleadores, con identidades de empleador y portales separados entre particiones. No se distribuyen descripciones de empleadores ni archivos de anotación. El decodificador posterior aplica comprobaciones de contradicción y evidencia explícita, y ciertas afirmaciones directas pueden generar una sugerencia cuando el clasificador se abstiene.

## Capacidades

- Extracción de información estructurada por línea de descripciones de empleo en inglés y japonés, con número de línea, cita exacta, campo, valor y método.
- Clasificación de nueve campos: inglés, japonés (con códigos de nivel como `n2`), modalidad de trabajo, solicitudes desde el extranjero, patrocinio de visado, habilidades, años de experiencia, rangos salariales en yenes y otras cualificaciones.
- Detección de contradicciones y verificación de evidencia explícita mediante decodificador de reglas.
- Salida con puntuación de clasificador no calibrada (las reglas directas devuelven puntuación nula); los campos públicos permanecen nulos y `publishable` es siempre falso.
- Ejecución en CPU con NumPy, con opción de aceleración mediante GCC y OpenMP en Linux.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido. No es un modelo de generación de texto general.

## Casos de uso

- Revisión asistida de ofertas de empleo en portales japoneses: el modelo procesa descripciones de hasta 300 líneas y propone restricciones de residencia, visado o idioma con la cita exacta, para que un revisor humano valide cada afirmación antes de publicarla o etiquetarla.
- Auditoría de cumplimiento de anuncios: permite detectar menciones a requisitos de residencia o permisos de trabajo en inglés y japonés, con evidencia trazable, en flujos internos de revisión legal o de RRHH.
- Enriquecimiento de bases de datos de ofertas: integrado en un pipeline que recibe un JSON con un array `jobs` y devuelve sugerencias por campo, útil para etiquetar ofertas con modalidad, salario o nivel de idioma antes de indexarlas.
- Filtrado previo en buscadores de empleo: el parser puede marcar ofertas que mencionan patrocinio de visado o solicitudes desde el extranjero, siempre como propuesta a revisar, para priorizar la revisión manual.
- Investigación sobre extracción de información en textos legales o de RRHH: el checkpoint y el decodificador documentado sirven como referencia reproducible en CPU, con evaluación publicada sobre 200 ofertas de 64 empleadores.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con NumPy y requerir unos 2,4 GB de ficheros de modelo, es viable en servidores modestos o máquinas de desarrollo con varios GB de RAM.
- Análisis de tendencias salariales o de requisitos de idioma: las sugerencias de rango salarial en yenes y códigos de nivel de japonés permiten agregar estadísticas sobre corpus de ofertas, con la cautela de que las etiquetas son propuestas no calibradas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 200 ofertas de 64 empleadores, agrupando coincidencias distintas de oferta, campo y valor para cinco políticas (patrocinio, solicitudes desde el extranjero, japonés, inglés y modalidad de trabajo). El silencio no otorga verdaderos positivos.

| Método | Correctos | Extra | Perdidos | Precisión | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| Clasificador solo | 149 | 40 | 193 | 78,8 % | 43,6 % | 56,1 % |
| Primeras comprobaciones de evidencia | 142 | 7 | 200 | 95,3 % | 41,5 % | 57,8 % |
| Comprobaciones revisadas, exploratorio | 136 | 0 | 206 | 100 % | 39,8 % | 56,9 % |

El parser revisado emparejó 134 de esos 136 valores de política con la línea de referencia exacta. En los nueve campos obtuvo un F1 del 64,4 % con 73 predicciones extra, y recuperó solo 11 de 63 modalidades de trabajo. Las etiquetas fueron revisadas por máquina. La fila final es una comprobación de regresión, ya que el experimento anterior y la revisión de discrepancias informaron los cambios del decodificador; cero valores extra en estos ejemplos no implica precisión perfecta en ofertas nuevas.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU. El checkpoint ocupa 55.416.952 bytes y el modelo base cuantizado a 4 bits debe descargarse aparte (unos 2,4 GB de ficheros de modelo en total).
- RAM: varios GB disponibles, según la model card.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizó en una RTX 5090.
- Cabe en GPU de consumo: el modelo está pensado para CPU; el backbone base es una variante MLX de 4 bits, orientada a Apple Silicon, aunque el lector incluido ejecuta en CPU con NumPy.
- Despliegue: script `cpu.py` incluido, con lector propio; no compatible con vLLM, llama.cpp, Ollama, TGI ni pipelines estándar de text-generation o PEFT. Aceleración opcional con `gcc -O3 -ffp-contract=off -fPIC -shared -fopenmp -o unpack.so unpack.c` en Linux.
- Latencia y throughput: no disponibles; la model card indica que la implementación NumPy por defecto puede ser lenta y que la versión con OpenMP es más rápida.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El modelo es un adaptador especializado de extracción de información sobre Qwen3-4B-Instruct-2507, por lo que no es directamente comparable con LLMs generativos de propósito general. Como referencia del backbone:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dlcaio/gotoshigoto-job-parser | 13,85 M entrenados (LoRA + cabezas sobre Qwen3-4B) | 6.144 tokens por lote | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3-4B-Instruct-2507-4bit | 4B cuantizado a 4 bits | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso restringido: solo para revisión de texto de empleadores. Debe mantenerse alejado de currículums, decisiones individuales sobre candidatos, rechazo automático y asesoramiento migratorio.
- Las predicciones son incompletas y una cita real puede interpretarse erróneamente; `publishable` es siempre falso y los campos públicos permanecen nulos.
- La puntuación del clasificador no está calibrada; las reglas directas devuelven puntuación nula.
- La atención es causal: una excepción posterior en el texto puede no detectarse.
- Límites estrictos de entrada: 300 líneas por oferta, 1.000 caracteres por línea, 80 ofertas y 6.144 tokens por lote; el worker rechaza lotes demasiado largos.
- El recall es bajo (39,8 %–43,6 % en las políticas evaluadas) y la recuperación de modalidades de trabajo es especialmente débil (11 de 63).
- Las etiquetas de evaluación fueron revisadas por máquina; se necesita revisión humana independiente y empleadores nuevos antes de una decisión de publicación.
- Decisiones cercanas a un umbral pueden variar entre hardware debido al redondeo BF16 en pasos intermedios.
- No es compatible con pipelines estándar de text-generation ni PEFT; requiere el lector incluido.
- Solo soporta inglés y japonés; un valor de idioma `none` requiere una exención explícita.
- No se distribuyen descripciones de empleadores ni archivos de anotación, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlcaio/gotoshigoto-job-parser
- Aplicación Gotoshigoto: https://gotoshigoto.vercel.app/
- Modelo base MLX (snapshot fijado): https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit/tree/50d427756c6b1b2fe0c0a10f67fbda1fc8e82c1b
- Modelo Qwen3 original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Ejemplos locales: `example.json` (incluido en el repositorio del modelo)
- Checkpoint: `model.safetensors` (incluido en el repositorio del modelo)
- Configuración: `config.json` (incluido en el repositorio del modelo)
