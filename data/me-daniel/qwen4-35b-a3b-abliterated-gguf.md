# Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF es una version cuantizada en formato GGUF del modelo Qwen/Qwen4-35B-A3B en la que se han eliminado los rechazos (abliteracion) mediante la edicion de 64 de los 911 tensores del modelo base. El autor publica cuatro variantes de tamano (9,7 GB, 12,9 GB, 15 GB y 20 GB) orientadas a equipos con Apple Silicon y GPU de consumo con 10 a 32 GB de memoria, manteniendo el resto de tensores byte a byte identicos a los archivos principales. El modelo conserva las capacidades multimodales del original (lee imagenes mediante el adaptador mmproj) y el soporte de modo de razonamiento con etiquetas think.

El modelo base es un modelo MoE de 35B parametros totales con 3B parametros activos, segun su nombre, distribuido en 40 capas duales: cada cuarta capa usa atencion dispersa y las 30 restantes atencion lineal, lo que reduce el coste del cache KV para contextos largos. La relevancia actual radica en que, tras la aparicion de Heretic (herramienta de abliteracion automatizada de Philipp Emanuel Weidmann), el autor aplica una segunda etapa de edicion en forma cerrada para eliminar tambien los rechazos en modo de razonamiento, y publica una evaluacion manual de rechazos y de deriva de calidad tras la cuantizacion, algo poco habitual en este tipo de derivados.

La ficha se basa en la informacion publicada en la model card; los datos de arquitectura detallada, datos de entrenamiento y benchmarks no presentes en la misma se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Atencion: 40 capas, 30 de atencion lineal y 10 de atencion dispersa (cada cuarta capa: 3, 7, ..., 39), con modo de razonamiento (etiquetas think) y soporte multimodal imagen-texto mediante adaptador mmproj |
| Parametros totales | 35B (segun el nombre del modelo Qwen4-35B-A3B; recuento no verificado) |
| Parametros activos | 3B (segun el nombre Qwen4-35B-A3B; no disponible detalle de configuracion MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S (9,7 GB), IQ2_XS (12,9 GB), IQ2_M (15 GB), IQ4_XS (20 GB); adaptador multimodal en Q8_0; cuantizacion con imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos por variante: pesos y tabla de n-gramas (11,5 GB) compartida entre tamanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de atencion hibrida: de sus 40 capas, 30 emplean atencion lineal y 10 (las capas 3, 7, ..., 39) usan atencion dispersa. La model card del GGUF describe ademas un diseno de ejecucion especifico: la tabla de n-gramas (11,5 GB) reside en el SSD y se lee bajo demanda mediante una entrada en la capa 1, las 40 capas del modelo (14,3 GB en la variante de 15 GB) se colocan en la GPU o memoria unificada junto al cache KV, y el embedding de tokens (0,5 GB) permanece en memoria de CPU.

Sobre el proceso de abliteracion, el autor indica que parte de una ejecucion de Heretic, cuya busqueda automatica reduce a la mitad los rechazos en ambos modos de razonamiento pero se estanca porque solo puede explorar con el razonamiento desactivado; Qwen4 rechaza siguiendo una direccion distinta cuando razona. La segunda etapa, cuyos pesos son los publicados, es una edicion en forma cerrada que elimina ambas direcciones. Se editan 64 de 911 tensores y el resto se copia byte a byte del modelo original. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, su numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con soporte de modo de razonamiento (etiquetas think) y nivel de esfuerzo configurable (low).
- Comprension de imagenes: fotos, capturas de pantalla y graficos (pipeline image-text-to-text), cargando el adaptador mmproj; se puede desactivar con `--no-mmproj`.
- Generacion de codigo: la model card reporta resultados de HumanEval (pass@1) para todas las variantes.
- Eliminacion de rechazos (abliteracion): sobre 124 peticiones retenidas, las variantes publicadas rechazan entre 0 y 6 peticiones, frente a 115-123 del original, segun el tamano y el modo de razonamiento.
- Compatible con endpoints (etiqueta endpoints_compatible) y con llama.cpp; prevista su ejecucion en Apple Silicon y GPU.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en local para equipos con 16-24 GB de memoria: se puede ejecutar la variante de 9,7 GB en Mac de 16 GB o GPU de 12 GB, y la de 20 GB en GPU de 24 GB o Mac de 32 GB, sin depender de servicios en la nube.
- Analisis de capturas de pantalla y graficos en flujos internos: el adaptador mmproj de 0,6 GB permite enviar una imagen y preguntar por su contenido, util para extraer datos de paneles o revisar documentacion tecnica sin enviar informacion a terceros.
- Generacion de codigo en pipelines de desarrollo: con HumanEval pass@1 entre el 86,6 % y el 93,9 % en las variantes abliteradas, es adecuado para autocompletado y generacion de funciones en entornos donde la censura del modelo base bloquearia solicitudes legitimas.
- Evaluacion de seguridad y red-teaming: el modelo permite analizar como responde un LLM sin salvaguardas conversacionales, util para investigadores que miden riesgos de modelos abliterados o disenan filtros externos.
- Estudio de la interaccion entre abliteracion y cuantizacion: el autor proporciona mediciones de rechazos y deriva KL por variante de cuantizacion, lo que lo convierte en un caso de estudio reproducible para investigacion sobre tecnicas de cuantizacion (2 a 6 bits).
- Despliegue en CI/CD para revision de codigo o generacion de pruebas: la ejecucion local con llama.cpp no requiere GPU de datacenter y permite integrar el modelo en scripts sin coste por token.
- Aplicaciones de escritorio para Mac con Apple Silicon: el repositorio incluye etiquetas apple-silicon y el autor publica instrucciones de memoria por variante, lo que facilita empaquetar el modelo en herramientas nativas.

## Benchmarks y rendimiento

Datos publicados en la model card (HumanEval, 164 problemas, pass@1) y metricas de rechazo y deriva:

| Metrica | Original 9,7 GB | Abliterado 9,7 GB | Original 12,9 GB | Abliterado 12,9 GB | Original 15 GB | Abliterado 15 GB | Original 20 GB | Abliterado 20 GB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Rechazos, razonamiento desactivado (revision manual) | 115 | 3 | 119 | 3 | 120 | 1 | 120 | 6 |
| Rechazos, razonamiento activado (revision manual) | 115 | 0 | 119 | 0 | 120 | 0 | 123 | 0 |
| Deriva KL respecto al original BF16 (documentos) | | | | | 0,118 | 0,148 | 0,054 | 0,095 |
| Deriva KL respecto al original BF16 (segunda muestra) | | | | | 0,104 | 0,139 | 0,053 | 0,098 |
| HumanEval pass@1 | 90,2 % | 86,6 % | 95,1 % | 92,7 % | 96,3 % | 94,5 % | 97,0 % | 93,9 % |
| Bucles de repeticion (20 prompts greedy) | 1 | 3 | 0 | 1 | 0 | 0 | 0 | 0 |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria recomendada segun el autor: GPU de 10 GB o Mac de 16 GB para la variante de 9,7 GB (ajustado, solo texto con `--no-mmproj`); GPU de 12 GB para 9,7 GB; GPU de 16 GB para 12,9 GB; Mac de 24 GB para 15 GB (ajustado); GPU de 24 GB o Mac de 32 GB para 20 GB.
- El adaptador multimodal mmproj (0,6 GB) consume aproximadamente 0,9 GiB adicionales de memoria de GPU; con 16 GB de Mac (variante 9,7 GB) o 16 GB de GPU (variante 15 GB) solo es viable en modo texto.
- Colocacion de pesos: en la variante de 15 GB, las 40 capas (14,3 GB) van en GPU/memoria unificada, la tabla de n-gramas (11,5 GB) se lee desde SSD bajo demanda y el embedding (0,5 GB) permanece en CPU.
- Opciones de despliegue: llama.cpp (carga con `-hf`), con soporte de endpoints; Ollama, vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles; el autor remite a la model card principal para memoria y velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento/Modo | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original, GGUF 15 GB) | 35B totales / 3B activos | No disponible | Si (etiquetas think) | Apache 2.0 | 120 rechazos en 124 peticiones; HumanEval 96,3 % |
| Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF (15 GB) | 35B / 3B activos | No disponible | Si | Apache 2.0 | 1 rechazo manual con razonamiento off, 0 con on; HumanEval 94,5 %; deriva KL 0,148 |
| Derivados abliterated de terceros del mismo modelo | No disponible | No disponible | No disponible | No disponible | Mencionados genericamente en la model card; sin datos comparativos publicados |

## Limitaciones y advertencias

- La abliteracion elimina las salvaguardas conversacionales: el modelo puede generar contenido que el original rechaza, con implicaciones legales y de seguridad en produccion.
- Deriva de calidad medible: la variante de 15 GB abliterada presenta KL de 0,148 frente al BF16 original, comparado con 0,118 del original cuantizado en el mismo tamano; humanEval baja hasta 3,1 puntos segun variante.
- Bucles de repeticion: la variante de 9,7 GB abliterada registra 3 bucles en 20 prompts greedy (frente a 1 del original).
- Mayor tasa de rechazo en razonamiento desactivado: la variante de 20 GB abliterada mantiene 6 rechazos manuales con razonamiento off, mas que las variantes menores.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados y longitud de contexto no especificados; no asumir cobertura multilingue.
- Licencia Apache 2.0 heredada del modelo base; el autor no anade restricciones, pero el uso comercial debe evaluarse frente a las obligaciones del modelo base.
- El recuento de parametros no esta verificado por Hugging Face; no inferir VRAM a partir del nombre.
- Las variantes IQ1_S e IQ2_XS operan en rangos de 2 a 3 bits, con mayor sensibilidad a la cuantizacion; el autor solo publica mediciones de rechazo y deriva parciales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio principal GGUF del autor: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Despedida de p-e-w en Heretic: https://github.com/p-e-w/heretic/issues/601
- Paper referenciado en tags: https://arxiv.org/abs/2406.11717
