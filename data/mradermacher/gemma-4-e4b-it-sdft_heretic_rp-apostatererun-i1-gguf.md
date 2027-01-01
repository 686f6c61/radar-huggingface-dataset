# mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-i1-GGUF

## Resumen

`gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-i1-GGUF` es una compilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo `Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun`, una variante afinada (fine-tune) del modelo Gemma 4 E4B instruct, derivada a su vez de la familia Gemma de Google. La model card etiqueta el modelo como "abliterated" (eliminación selectiva de direcciones de rechazo) y lo orienta a conversación y a un uso de rol (RP, roleplay) menos restrictivo que el modelo base. El repositorio emplea licencia Apache-2.0 según sus metadatos.

El paquete incluye cuantizaciones de tipo weighted/imatrix (sufijo `i1`) en 25 variantes, desde IQ1_S (3,4 GB) hasta Q4_K_M (5,4 GB) y Q6_K, además de un fichero `imatrix` para generar cuantizaciones propias. El modelo fuente declara 7.463.013.674 parámetros totales en los metadatos del Hub, y la model card indica que es un modelo con capacidad de visión, por lo que los ficheros `mmproj` se alojan en el repositorio estático complementario.

Es relevante ahora porque ofrece una alternativa ejecutable en hardware de consumo (entre 4 y 6 GB de VRAM/RAM según cuantización) para tareas conversacionales en inglés, con la particularidad de ser un modelo modificado ("abliterated") cuya calidad y seguridad difieren sustancialmente del Gemma original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas indican `gemma4`, `transformers`, modelo de visión) |
| Parametros totales | 7.463.013.674 (metadatos del Hub; el nombre "E4B" sugiere arquitectura tipo Mixture-of-Experts con ~4B activos, dato no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (sufijo `i1`, weighted/imatrix); también versión estática en repositorio aparte |
| Idiomas soportados | english (campo `language: - en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (quantized by mradermacher) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en los datos proporcionados. Las etiquetas indican `gemma4` (familia Gemma 4 de Google), `transformers`, `conversational` y `abliterated`. El sufijo "E4B" y las etiquetas sugieren una variante Mixture-of-Experts de ~4B parámetros activos, aunque este punto no está confirmado en la información disponible. El modelo es un fine-tune del siguiente eslabón: `Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun`, que a su vez aparece etiquetado como `Heretic`, `RP` y `Apostate`, indicando modificaciones de "abliteration" y ajuste para roleplay.

Tampoco se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La model card se limita a enlazar la fuente y describir las cuantizaciones generadas con método weighted/imatrix (`i1`). La innovación destacable a nivel de distribución es la familia completa de cuantizaciones (incluidas IQ y Q de la serie `i1`) y el fichero `imatrix` para que terceros generen sus propias versiones, así como la separación de `mmproj` para la variante de visión.

## Capacidades

- Generación de texto conversacional y de rol (etiquetas `conversational`, `RP`).
- Capacidad de visión: la model card indica "This is a vision model", con ficheros `mmproj` en el repositorio de cuantizaciones estáticas.
- Uso como modelo "abliterated": se ha eliminado o atenuado la tendencia a rechazar peticiones del modelo base, orientado a roleplay y conversación sin restricciones.
- Idiomas: inglés (declarado en `language: en`).
- No se dispone de información sobre tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio o capacidades multilingües adicionales.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está ajustado específicamente para roleplay (`RP`) y con "abliteration" para reducir rechazos, lo que lo hace apto para asistentes de ficción y personajes; las cuantizaciones Q4_K_M (5,4 GB) permiten ejecutarlo en GPUs de consumo.
- Simuladores de conversación y entrenamiento en entornos controlados: por su orientación a conversación multi-turno y su reducción de reticencia, puede emplearse en prototipos de chatbots de rol o entrenamiento de guiones.
- Análisis de imágenes con modelo cuantizado: al ser un modelo de visión, puede usarse con llama.cpp/multimodal (`mmproj` en el repo estático) para descripción de imágenes y diálogo sobre ellas en local.
- Evaluación de cuantizaciones (benchmarking de calidad): el repositorio ofrece 25 variantes GGUF (desde IQ1_S hasta Q6_K), útil para estudiar el impacto de la cuantización en calidad y tamaño dentro de un pipeline de desarrollo.
- Despliegue offline en portátiles y estaciones sin GPU: las variantes IQ2/IQ3 (3,6-5,1 GB) permiten ejecutar el modelo en CPU o GPUs consumer con llama.cpp/Ollama.
- Experimentos de alineación y seguridad: por su carácter abliterated, es útil para estudiar diferencias de comportamiento frente al Gemma 4 base en un marco de evaluación controlado.
- Investigación en roleplay y estilos conversacionales en inglés: datos y fine-tunes de este tipo sirven como punto de partida para trabajos sobre generación de diálogo con personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización (tamaño del fichero GGUF): IQ1_S 3,4 GB, IQ2_XS 3,7 GB, IQ2_M 3,9 GB, IQ3_XXS 4,1 GB, Q2_K 4,5 GB, IQ3_S 4,7 GB, IQ4_XS 5,1 GB, Q4_K_S 5,3 GB, Q4_K_M 5,4 GB; añadir ~0,5-1 GB de overhead de contexto y buffers.
- Cabe en GPU consumer: RTX 3060 12 GB, RTX 4060 8 GB (Q4_K_M), RTX 4070/4080/4090, así como en Apple Silicon (M1/M2/M3 con 8-16 GB unificados).
- GPU recomendadas para mayor throughput: RTX 4090, L4, A10G; para cuantizaciones grandes (Q5_K_M, Q6_K) se recomienda 12 GB o más.
- Opciones de despliegue: llama.cpp (vía GGUF), Ollama, text-generation-webui, vLLM (soporte GGUF limitado), servidores GGUF genéricos. El tag `endpoints_compatible` indica compatibilidad con endpoints del Hub.
- Latencia y throughput: no disponibles en la información proporcionada. Con Q4_K_M en GPU consumer se espera un throughput típico de decenas de tokens/s, pero es una estimación no publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Orien. | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Este modelo (`gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-i1-GGUF`) | 7,46B totales (metadatos) | no disponible | Roleplay, abliterated, visión | apache-2.0 | HF, GGUF | 25 cuantizaciones `i1` |
| Modelo base (`Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun`) | 7,46B | no disponible | Roleplay, abliterated | apache-2.0 | HF | Pesos completos, sin cuantizar |
| Cuantizaciones estáticas (`mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-GGUF`) | 7,46B | no disponible | Roleplay, abliterated, visión | apache-2.0 | HF, GGUF | Incluye `mmproj`, sin imatrix |
| Gemma 4 E4B it original (Google) | no confirmado | no disponible | Asistente general | no disponible | HF | Referencia no incluida en la búsqueda; sin datos verificados |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El modelo está "abliterated": se ha reducido intencionadamente la tendencia a rechazar peticiones, por lo que puede generar contenido sensible, ofensivo o inapropiado sin las salvaguardas del modelo base de Google.
- Idioma limitado a inglés (`language: en`); no consta soporte multilingüe.
- No hay benchmarks publicados; no se puede garantizar calidad comparable al Gemma 4 original.
- Riesgo de alucinación: inherente a modelos de este tamaño y, en ausencia de evaluaciones publicadas, no cuantificable.
- Licencia Apache-2.0 declarada por el autor de la cuantización, pero el modelo base procede de un fine-tune de terceros sobre Gemma 4 de Google; conviene verificar las condiciones de la licencia original de Gemma antes de uso comercial.
- La variante de visión requiere los ficheros `mmproj` del repositorio estático; sin ellos solo funciona como modelo de texto.
- Las cuantizaciones de baja precisión (IQ1/IQ2, Q2_K) pueden degradar significativamente la calidad; la model card advierte explícitamente "lower quality", "very low quality" en varias de ellas.
- El repositorio ocupa 111 GB por la suma de todas las variantes; no es necesario descargarlo completo.

## Enlaces

- Repositorio GGUF imatrix (este modelo): https://huggingface.co/mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-i1-GGUF
- Repositorio de cuantizaciones estáticas (incluye `mmproj`): https://huggingface.co/mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-GGUF
- Modelo base: https://huggingface.co/Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun
- Página de descargas de mradermacher: https://hf.tst.eu/model#gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
