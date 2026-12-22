# meepen/Marrow-1.5-30B-MLX-4bit

## Resumen

Marrow-1.5-30B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal meepen/Marrow-1.5-30B, orientado a generación de texto e imagen-texto, con especial énfasis en roleplay, escritura creativa y prosa. Lo publica el usuario meepen en Hugging Face y se distribuye bajo licencia Apache 2.0. La cuantización es de tipo afín con `group_size=64` y se generó con `mlx-vlm` 0.8.5.

El modelo está pensado para ejecutarse en Apple Silicon mediante MLX, lo que permite desplegar un modelo de 30B en equipos con memoria unificada. Soporta seis idiomas (inglés, francés, italiano, japonés, coreano y ruso) y dispone de un modo de razonamiento nativo denominado Muse-Glimmer, que el autor recomienda mantener activado. Su relevancia radica en ofrecer una alternativa cuantizada y ejecutable localmente para tareas creativas y conversacionales de largo alcance, aunque la verificación publicada por el autor se limita a la carga de pesos y configuración en Linux x86_64, sin mediciones de rendimiento en GPU Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura `muse_glimmer`) |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, `group_size=64` |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `muse_glimmer` y del pipeline `image-text-to-text`, lo que indica que el modelo base acepta entradas de imagen y texto. El autor remite a la model card del modelo base (meepen/Marrow-1.5-30B) para la metodología completa, los benchmarks y los detalles de entrenamiento, que no se incluyen en esta ficha.

El único detalle técnico verificable de esta versión es el proceso de cuantización: cuantización afín de 4 bits con `group_size=64`, convertida mediante `mlx-vlm` 0.8.5. El autor indica que la conversión se verificó para la carga de pesos y configuración con `mlx[cpu]` en Linux x86_64, pero que no se ha medido la velocidad de inferencia en GPU Metal sobre Apple Silicon.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es `image-text-to-text`, por lo que admite entradas de imagen junto con texto.
- Escritura creativa y prosa: el modelo está etiquetado y ajustado para roleplay, escritura creativa y prosa.
- Modo de razonamiento nativo Muse-Glimmer: el autor recomienda mantenerlo activado, ya que el modelo se entrenó con razonamiento habilitado.
- Conversación multi-turno: etiqueta `conversational`.
- Soporte multilingüe en inglés, francés, italiano, japonés, coreano y ruso.
- Tool calling y function calling: el autor incluye ajustes de muestreo recomendados para "General Chat / Code / Tool Calling", lo que sugiere soporte, aunque no se detallan formatos ni esquemas.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explícita en la información proporcionada.

## Casos de uso

- Escritura creativa y narrativa: con ajustes de muestreo recomendados (`temperature=0.8`, `top_p=0.95`, `min_p=0.05`), el modelo puede generar escenas, relatos y prosa de forma local en Apple Silicon, sin depender de servicios en la nube.
- Roleplay y sesiones largas: el autor sugiere una `repetition_penalty` opcional de 1.05 a 1.08 para sesiones muy largas, lo que indica que el modelo está pensado para conversaciones extendidas de personajes.
- Asistente conversacional multilingüe: al cubrir seis idiomas, puede atender usuarios en inglés, francés, italiano, japonés, coreano y ruso desde un único despliegue local.
- Descripción y análisis de imágenes: al ser un modelo image-text-to-text, puede generar descripciones o responder preguntas sobre imágenes en flujos de trabajo locales.
- Generación de código y chat general con tool calling: el autor proporciona parámetros de muestreo específicos para código y tool calling, lo que permite integrarlo en asistentes de desarrollo.
- Prototipado e investigación en local: al ser una cuantización de 4 bits en MLX, es adecuada para experimentar con un modelo de 30B en equipos Apple sin infraestructura de GPU dedicada.
- Evaluación de cuantizaciones: útil para comparar el impacto de la cuantización afín de 4 bits frente al modelo base en tareas creativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite a la model card del modelo base (meepen/Marrow-1.5-30B) para los benchmarks y la metodología de evaluación, que no se incluyen en esta ficha. Tampoco se ha medido la velocidad de inferencia en GPU Metal sobre Apple Silicon.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma verificada. El tamaño del repositorio es de 19,5 GB, lo que da una referencia del espacio en disco necesario para los pesos cuantizados.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (chips de la serie M con memoria unificada).
- Compatibilidad con GPU de consumo: no confirmada; el autor solo verificó la carga de pesos y configuración con `mlx[cpu]` en Linux x86_64.
- Opciones de despliegue: `mlx-vlm` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta versión.
- Latencia y throughput: no disponibles; el autor indica explícitamente que no ha medido la velocidad en GPU Metal.

Ejemplo de uso proporcionado por el autor:

```bash
pip install -U mlx-vlm
mlx_vlm.generate \
  --model meepen/Marrow-1.5-30B-MLX-4bit \
  --max-tokens 1024 \
  --temperature 0.8 \
  --top-p 0.95 \
  --prompt "Write a brief noir scene set on a rainy pier."
```

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Recuento de parámetros sin verificar: el tamaño de 30B proviene del nombre del modelo y no de un recuento verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Verificación limitada: la conversión solo se verificó para la carga de pesos y configuración con `mlx[cpu]` en Linux x86_64; el rendimiento en GPU Metal sobre Apple Silicon no está medido.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que limita la planificación de casos de uso con documentos largos.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento, no detallados aquí.
- Idiomas: solo se declaran seis idiomas; no hay información sobre el rendimiento en español.
- Parámetros de muestreo: el autor recomienda mantener el modo de razonamiento activado y unos ajustes concretos; desviarse de ellos puede degradar la calidad en roleplay y escritura creativa.

## Enlaces

- Hugging Face: https://huggingface.co/meepen/Marrow-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B
- Librería mlx-vlm: no se proporciona enlace directo en la información disponible.
