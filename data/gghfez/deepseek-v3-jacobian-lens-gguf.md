# gghfez/deepseek-v3-jacobian-lens-GGUF

## Resumen

`gghfez/deepseek-v3-jacobian-lens-GGUF` es una conversión a formato GGUF del modelo `kbrauer/deepseek-v3-jacobian-lens`, una herramienta de interpretabilidad basada en la técnica de "Jacobian lens" (análisis de la matriz jacobiana de las activaciones internas de un LLM). El autor de la conversión, `gghfez`, publica los pesos cuantizados para su uso con la variante `ik_llama.cpp`, probada junto con los modelos DeepSeek R1-0528 y DeepSeek V3-0324.

Aunque el nombre del repositorio sugiere relación con DeepSeek V3, los metadatos del Hub indican un total de 3.082.813.440 parámetros y un tamaño de repositorio de 6,2 GB, coherente con un módulo de análisis o sonda de capa intermedia y no con un LLM completo de miles de millones de parámetros de contexto. El uso previsto es la investigación en interpretabilidad mecanicista: inspeccionar representaciones internas de DeepSeek V3/R1 durante la inferencia.

La ficha recoge la información disponible; el autor no ha publicado datos de arquitectura, entrenamiento, licencia ni benchmarks, por lo que muchos campos figuran como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de análisis Jacobian lens; base: `kbrauer/deepseek-v3-jacobian-lens`) |
| Parametros totales | 3.082.813.440 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles de cuantización no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |
| Tamano del repo | 6,2 GB |
| Modelo base | `kbrauer/deepseek-v3-jacobian-lens` |
| Descargas / likes | 81 / 0 |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura, los datos de entrenamiento, el proceso de ajuste (RLHF/DPO/SFT) ni innovaciones técnicas concretas en la información disponible. Los tags del repositorio (`jlens`, `jacobian-lens`, `interpretability`) indican que se trata de un artefacto orientado a interpretabilidad: probablemente una sonda o matriz derivada de la Jacobiana de activaciones de DeepSeek V3, cuyos pesos se han convertido a GGUF para ejecutarse con una build específica de `ik_llama.cpp`.

El README indica que la conversión se ha probado junto con `deepseek-R1-0528` y `deepseek-v3-0324`. El uso de `ik_llama.cpp` sugiere que el módulo requiere modificaciones de runtime para ambos: cargar los pesos GGUF y aplicar el análisis Jacobian sobre las activaciones durante el forward pass.

## Capacidades

- Exploración de representaciones internas: inspección de activaciones y direcciones jacobianas de capas intermedias de DeepSeek V3/R1.
- Visualización de mapas de atención o sensibilidad (según las imágenes del README, que muestran capturas de pantalla de las pruebas con DeepSeek R1-0528).
- Compatibilidad con `ik_llama.cpp` del autor (`gghfez/ik_llama.cpp`), una variante del runtime llama.cpp modificada para soportar el análisis.
- Generación de texto nativa: no disponible (el artefacto no es un LLM de propósito general, es una sonda de interpretabilidad).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Multilingüismo: no disponible.

## Casos de uso

- Investigación de interpretabilidad mecanicista en DeepSeek V3/R1: cargar el GGUF con `ik_llama.cpp` para extraer direcciones jacobianas de activaciones y analizar qué características se codifican en capas intermedias del modelo objetivo.
- Auditoría de razonamiento en R1-0528: aplicar la sonda durante la generación en cadena (etiquetas think) para observar cómo cambian las direcciones de representación ante pasos de razonamiento.
- Debug de prompts: comparar las activaciones jacobianas entre dos prompts casi idénticos para detectar diferencias en cómo el modelo interpreta instrucciones.
- Reproducción de experimentos de interpretabilidad en presupuesto local: al estar en GGUF, permite ejecutar el análisis con hardware moderado en lugar de requerir el despliegue completo de un DeepSeek V3 en BF16.
- Desarrollo de nuevos métodos de probing: usar la sonda como baseline contra el que comparar otras técnicas (SAE, logit lens, patch patching).
- Integración en pipelines de CI de investigación: automatizar la extracción de métricas jacobianas en evaluaciones de seguridad o alineación de DeepSeek V3/R1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El README solo incluye dos capturas de pantalla de la prueba con DeepSeek R1-0528 sin métricas numéricas asociadas.

## Requisitos de hardware

- VRAM estimada: 6,2 GB en disco corresponde aproximadamente a un archivo GGUF; según cuantización (Q4/Q5/Q8), la VRAM de inferencia suele oscilar entre 2 y 6 GB. Dato exacto no disponible.
- GPU recomendadas: no disponible específicamente; por tamaño, cualquier GPU con 6-8 GB de VRAM debería poder cargar la cuantización.
- Cabida en GPU de consumo: dado el tamaño, previsiblemente sí en RTX 3060/4060/4090, aunque el requisito real depende del modelo objetivo DeepSeek V3/R1 (que sí requiere múltiples GPUs de alta gama).
- Despliegue: compatibilidad declarada con `gghfez/ik_llama.cpp` (fork de llama.cpp). No aparece soporte indicado para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gghfez/deepseek-v3-jacobian-lens-GGUF` | 3.082.813.440 (metadatos Hub) | No disponible | GGUF | No disponible | Hugging Face, 81 descargas |
| `kbrauer/deepseek-v3-jacobian-lens` (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otras sondas de interpretabilidad (logit lens, SAE) para DeepSeek V3/R1 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de alternativas comparables con métricas públicas en la información proporcionada.

## Limitaciones y advertencias

- No existe licencia indicada en los metadatos ni en el README: no se puede asumir uso comercial sin consultar con el autor.
- Es un artefacto de investigación en interpretabilidad, no un modelo listo para inferencia en aplicaciones de usuario: la salida esperada es análisis jacobiano, no texto generado.
- Requiere una build específica (`ik_llama.cpp`) muy probablemente modificada; no funcionará en el runtime llama.cpp estándar ni en otros servidores convencionales.
- La arquitectura, precisión y procedimiento de conversión no están documentados: hay riesgo de que el GGUF no reproduzca exactamente los resultados del modelo base en PyTorch.
- Se ha probado explícitamente solo con `deepseek-R1-0528` y `deepseek-v3-0324`: no se garantiza compatibilidad con otras versiones de DeepSeek V3/R1.
- Las cifras de benchmarks y latencia no están publicadas.
- Los sesgos del modelo subyacente DeepSeek V3/R1 no se abordan en esta ficha específica; el artefacto hereda los del modelo que analiza.

## Enlaces

- Repositorio GGUF: https://huggingface.co/gghfez/deepseek-v3-jacobian-lens-GGUF
- Modelo base: https://huggingface.co/kbrauer/deepseek-v3-jacobian-lens
- Repositorio de runtime: https://github.com/gghfez/ik_llama.cpp
- Autor: https://huggingface.co/gghfez
