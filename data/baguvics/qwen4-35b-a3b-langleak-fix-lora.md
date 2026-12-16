# Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA

## Resumen

Qwen4-35B-A3B-langleak-fix-LoRA es un adaptador LoRA (PEFT) publicado por Baguvics sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales y 3.000 millones activos según la nomenclatura del identificador. El adaptador aborda un problema concreto y documentado del modelo base: la mezcla de idiomas o *language leak*, es decir, la aparición de caracteres chinos o palabras en inglés dentro de respuestas generadas en alemán, ruso, japonés y otros idiomas (issue QwenLM/Qwen4#15).

El proyecto nace para corregir ese comportamiento mediante un ajuste fino con ORPO sobre un conjunto de 14 idiomas (ruso, ucraniano, alemán, francés, español, húngaro, griego, árabe, hebreo, hindi, tailandés, coreano, japonés y chino). El adaptador se distribuye en formato GGUF para cargarse en llama.cpp y también como ficheros PEFT/safetensors. El autor mantiene además un benchmark propio, langleak-bench, con el que mide la tasa de fugas antes y después de aplicar el adaptador, y advierte explícitamente del conflicto de interés que supone evaluar sus propios parches en su propio benchmark.

Es relevante ahora porque los modelos multilingües de gran tamaño siguen mostrando interferencias entre idiomas en producción, y este tipo de adaptadores ligeros (44 MB en F16) permiten mitigar el problema sin reentrenar el modelo base ni cambiar el pipeline de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base MoE (Qwen/Qwen4-35B-A3B) |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; no inferir tamaño de pesos a partir de él) |
| Parámetros activos | No disponible (el modelo base es MoE según los tags, pero no se detalla el número de expertos activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF F16 (adaptador de 44 MB); ficheros PEFT/safetensors; el modelo base se probó con Unsloth UD-IQ4_XS |
| Idiomas soportados | Ruso, ucraniano, alemán, francés, español, húngaro, griego, árabe, hebreo, hindi, tailandés, coreano, japonés, chino (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/safetensors y GGUF (F16 para el adaptador) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se inyecta sobre los pesos del modelo base Qwen4-35B-A3B, un transformer con arquitectura MoE. El entrenamiento se realizó con ORPO (Odds Ratio Preference Optimization), una técnica de alineación que combina ajuste supervisado y optimización de preferencias en una sola fase sin necesidad de un modelo de recompensa separado. El objetivo del entrenamiento es penalizar las respuestas con contaminación lingüística (caracteres chinos o palabras inglesas insertadas en respuestas en otros idiomas) frente a respuestas limpias.

El adaptador se distribuye como un único fichero GGUF F16 de 44 MB, pensado para cargarse con `--lora` en llama.cpp (build 13015 o posterior). El autor indica que el adaptador toca pesos distintos a los del LoRA de LPFchan, por lo que ambos pueden apilarse. Adicionalmente, el repositorio incluye un fichero opcional de "cabeza" (output matrix) que cubre 12 idiomas (excluye japonés y chino) y se carga como un segundo LoRA tras el adaptador principal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni la configuración de hiperparámetros del LoRA.

## Capacidades

- Corrección de *language leak*: reduce la aparición de caracteres chinos y palabras en inglés en respuestas generadas en los 14 idiomas cubiertos.
- Generación de texto multilingüe (heredada del modelo base).
- Compatibilidad con llama.cpp mediante carga de adaptadores LoRA (`--lora`).
- Apilamiento con otros adaptadores: funciona junto al LoRA de LPFchan (`qwen4-35b-a3b-multilingual-fix.gguf`) y con el fichero de cabeza opcional del propio repositorio.
- Soporte de modo de razonamiento del modelo base: las mediciones se realizaron con *thinking* desactivado; no se reportan resultados con *thinking* activado.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Atención al cliente multilingüe: el adaptador reduce la probabilidad de que una respuesta en alemán, ruso o español contenga caracteres chinos o palabras inglesas, lo que mejora la calidad percibida en conversaciones con usuarios no angloparlantes.
- Generación de contenido editorial en idiomas distintos del inglés: útil para redactar artículos, fichas de producto o documentación en los 14 idiomas cubiertos sin contaminación lingüística.
- Despliegue en llama.cpp con adaptador ligero: al ser un fichero GGUF de 44 MB, se puede añadir a una instalación existente de Qwen4-35B-A3B sin reentrenar ni reempaquetar el modelo base.
- Evaluación de calidad lingüística: el autor mantiene langleak-bench, un benchmark reproducible (DOI 10.5281/zenodo.25027455) que permite medir la tasa de fugas antes y después de aplicar el adaptador en un caso de uso concreto.
- Traducción y localización: el adaptador puede acompañar a pipelines de traducción automática para reducir la mezcla de idiomas en la salida, especialmente en idiomas no latinos como ruso, árabe, hindi, tailandés, coreano, japonés y chino.
- Investigación sobre interferencia lingüística en modelos MoE: el adaptador y su benchmark asociado sirven como caso de estudio reproducible para estudiar *code-switching* no deseado en modelos multilingües.
- Integración con otros adaptadores: en escenarios donde ya se usa el LoRA de LPFchan, el apilamiento de ambos reduce la tasa de fugas del 24,8 % al 3,9 % en el conjunto principal según las mediciones del autor.

## Benchmarks y rendimiento

El autor reporta resultados con langleak-bench (versión 0.1.0 para la tabla principal, 0.4.0 para el apilamiento con LPFchan). Las cifras miden respuestas con al menos una fuga lingüística, con *thinking* desactivado, sobre 15 idiomas.

| Configuración cargada | Conjunto sellado (de 270) | Conjunto principal (de 540) |
|---|---:|---:|
| Nada (modelo sin cambios) | 123 (45,6 %) | 263 (48,7 %) |
| Solo LoRA de LPFchan | 68 (25,2 %) | 134 (24,8 %) |
| Solo este adaptador | 34 (12,6 %) | 75 (13,9 %) |
| Ambos adaptadores | 18 (6,7 %) | 21 (3,9 %) |

Mediciones adicionales reportadas por el autor:

- Apilamiento con LPFchan en langleak-bench 0.4.0, conjunto principal, seis semillas: 23 de 540 respuestas con fuga, 186 de 186 controles superados.
- Fichero de cabeza (12 idiomas, sin japonés ni chino), conjunto retenido, una ejecución, dos semillas, langleak-bench 0.3.2: 3 de 144 respuestas con palabra extranjera; con adaptador + LoRA de LPFchan en la misma ejecución: 7 de 144 (brazo de referencia).

Advertencia del autor: estas cifras se obtuvieron con el LoRA de LPFchan v3.1, una descarga del modelo del 2026-12-04 y la tabla de n-gramas de la cuantización Q8_0 en lugar de la que incluye UD-IQ4_XS. El autor señala conflicto de interés por evaluar sus propios parches en su propio benchmark.

## Requisitos de hardware

- El adaptador en sí ocupa 44 MB en F16 y se carga junto al modelo base; los requisitos de VRAM vienen determinados por Qwen4-35B-A3B, no por el adaptador.
- No se dispone de cifras de VRAM para el modelo base en la información proporcionada; el autor probó la cuantización Unsloth UD-IQ4_XS en llama.cpp.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantización elegida.
- Opciones de despliegue: llama.cpp (build 13015 o posterior, commit `db7654fe6`), con `--jinja --lora <fichero>`. LM Studio, Ollama y Strata no cargan adaptadores; para esos entornos el autor publica una build fusionada en Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF. Existe una build MLX de la comunidad para Mac, no medida por el autor.
- Latencia y throughput: el autor indica que el par de adaptadores es "varios por ciento más lento"; no se dan cifras concretas.
- No probado por el autor: LM Studio, Ollama, vLLM, MLX, otras cuantizaciones, imágenes y la carga de los ficheros PEFT del repositorio.

## Comparativa con modelos similares

| Modelo / adaptador | Tipo | Idiomas cubiertos | Tasa de fugas (conjunto principal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B sin cambios | Modelo base MoE | 15 (medidos) | 48,7 % (263/540) | Apache 2.0 (según repo) | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA | 15 | 24,8 % (134/540) | No disponible | Hugging Face |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA (este) | LoRA | 14 | 13,9 % (75/540) | Apache 2.0 | Hugging Face |
| Este adaptador + LoRA de LPFchan | Apilamiento | 15 | 3,9 % (21/540) | Apache 2.0 | Hugging Face |
| Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF | Build fusionada | 14 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

Las cifras de la tabla provienen del propio autor del adaptador y del benchmark langleak-bench, por lo que deben interpretarse con la cautela del conflicto de interés declarado.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos del adaptador; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no se reportan métricas de alucinación; el adaptador no está diseñado para reducirla.
- Defectos conocidos declarados por el autor: el código solicitado en otro idioma puede seguir rompiéndose; las respuestas en coreano del par de adaptadores pueden reescribir nombres; el par es varios por ciento más lento. Si el par empeora el caso de uso, recomienda cargar solo este adaptador.
- El fichero de cabeza cubre 12 idiomas y excluye japonés y chino; no se midió en el conjunto principal.
- Cobertura limitada a 14 idiomas; el comportamiento en otros idiomas no está medido.
- Las mediciones se hicieron con *thinking* desactivado y con una única cuantización (UD-IQ4_XS); no hay datos para otras cuantizaciones ni con razonamiento activado.
- LM Studio, Ollama y Strata no cargan adaptadores; en esos entornos hay que usar la build fusionada o fusionar manualmente con `tools/merge_gguf.py`.
- Los ficheros PEFT/safetensors del repositorio no fueron probados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de desplegar en producción.
- Conflicto de interés: el autor mantiene el benchmark con el que evalúa sus propios adaptadores.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Build fusionada GGUF: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF
- LoRA de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Benchmark langleak-bench: https://github.com/baguvics/langleak-bench
- Paquete PyPI: https://pypi.org/project/langleak-bench/
- Leaderboard: https://baguvics.github.io/langleak-bench/
- Repositorio del fix: https://github.com/baguvics/qwen4-langleak-fix
- Resultados de Qwen4 en langleak-bench: https://github.com/baguvics/langleak-bench/blob/main/results/qwen4-35b-a3b/README.md
- DOI del benchmark: https://doi.org/10.5281/zenodo.25027455
- Issue de Qwen4 sobre mezcla de idiomas: https://github.com/QwenLM/Qwen4/issues/15
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
