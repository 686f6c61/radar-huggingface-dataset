# arunp0/nandi-grievance-indic

## Resumen

Nandi (`nandi-grievance-indic`) es un clasificador de texto encoder de 560 millones de parámetros, construido sobre XLM-RoBERTa-large, desarrollado por Arun Prabhakaran (LatentAILabs) como una release personal independiente. Su función es leer una queja o reclamación de un cliente en hindi, hinglish, otras diez lenguas indias o inglés, y devolver una de 53 categorías de reclamación, las tres principales con sus probabilidades y un nivel de urgencia (P1/P2/P3). Las categorías siguen las listas oficiales de los organismos reguladores y sistemas de reclamación de la India: RBI (banca), IRDAI (seguros), CPGRAMS (servicios del gobierno central), TRAI/DoT (telecomunicaciones) y la línea nacional de consumo, además de una clase "no es una reclamación".

El modelo resuelve el problema del enrutado de tickets de atención al cliente en un contexto multilingüe y con mezcla de códigos (code-mixed), típico del mercado indio, donde los usuarios alternan hindi, inglés y transliteraciones latinas en el mismo mensaje. Frente a un LLM grande en modo zero-shot, Nandi ofrece la ventaja de ejecutarse localmente en CPU o GPU, sin llamadas a API, con licencia Apache-2.0 y un tamaño que permite despliegue en producción con latencia baja.

La arquitectura es un transformer encoder (XLM-RoBERTa-large) con mean pooling y dos cabezas pequeñas: una de 53 vías para la categoría y otra de 3 vías para la urgencia. La longitud de entrada está limitada a 512 tokens. Es relevante ahora porque demuestra que un modelo compacto y especializado puede acercarse a un LLM unas 60 veces mayor en una tarea de clasificación concreta, a un coste computacional muy inferior, aunque con limitaciones claras en urgencia y en la detección de falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) con mean pooling y dos cabezas de clasificación (53 categorías y 3 niveles de urgencia) |
| Parametros totales | 559.890.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (los textos más largos se truncan) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones específicas) |
| Idiomas soportados | Hindi, inglés, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar, panyabí, urdu, odia y multilingüe; en escritura nativa y romanizada (hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Nandi parte de FacebookAI/xlm-roberta-large, un encoder transformer multilingüe de aproximadamente 560 millones de parámetros. Sobre la representación pooled (mean pooling) se añaden dos cabezas: una de clasificación de 53 vías para la categoría de reclamación y otra de 3 vías para la urgencia (P1, P2, P3). La inferencia se realiza mediante un módulo `router.py` que expone una API `route()` y `route_batch()`, y un `taxonomy.py` que contiene las 53 categorías, sus descripciones y su mapeo a las listas oficiales.

El entrenamiento se realizó durante 3 épocas sobre 109.776 reclamaciones y no-reclamaciones sintéticas en 13 idiomas, generadas con un modelo escritor distinto del usado para el conjunto de test sintético. Todos los datos de entrenamiento son sintéticos, lo que explica la diferencia entre el rendimiento en el test sintético (macro-F1 de 0,909) y en el conjunto ciego de publicaciones reales (macro-F1 de 0,428). No se documenta el uso de RLHF o DPO, algo esperable en un encoder de clasificación. La innovación principal es el enfoque de dos cabezas sobre un encoder multilingüe con soporte explícito de texto code-mixed y romanizado, junto con una taxonomía alineada con los organismos reguladores indios.

## Capacidades

- Clasificación de reclamaciones en 53 categorías alineadas con RBI, IRDAI, CPGRAMS, TRAI/DoT y la línea nacional de consumo, más una clase "no es una reclamación".
- Devolución de las tres categorías principales con sus probabilidades y un nivel de confianza.
- Detección de dominio (banca, seguros, telecomunicaciones, consumo, gobierno, etc.) asociado a la categoría.
- Estimación de urgencia en tres niveles (P1, P2, P3) con probabilidades por nivel, marcada como experimental.
- Soporte multilingüe en 13 idiomas indios e inglés, en escritura nativa y romanizada, incluyendo hinglish y texto code-mixed.
- Ejecución local en CPU o GPU sin llamadas a API externas.
- API Python con `route()` para una sola entrada y `route_batch()` para lotes.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un clasificador puro de texto.

## Casos de uso

- Enrutado automático de tickets en atención al cliente: el modelo lee la reclamación y la asigna a la categoría y dominio correctos, permitiendo dirigirla al equipo adecuado con revisión humana para los casos de baja confianza.
- Triaje de quejas en banca digital: detecta reclamaciones sobre UPI, transferencias no recibidas o fraude y las clasifica en categorías como `bank.digital_banking` o `bank.fraud_unauthorised_txn`, con la ventaja de procesar hinglish y texto romanizado habitual en estos canales.
- Gestión de reclamaciones de seguros: clasifica quejas según las categorías de IRDAI, facilitando el cumplimiento de plazos regulatorios y la derivación al departamento correspondiente.
- Clasificación de quejas de telecomunicaciones: enruta reclamaciones de TRAI/DoT sobre facturación, cobertura o portabilidad, con soporte para usuarios que escriben en su lengua materna o en mezcla con inglés.
- Filtrado de no-reclamaciones: identifica mensajes de agradecimiento o consultas que no son quejas y los envía a la clase `none.out_of_scope`, reduciendo el ruido en los sistemas de gestión de casos (con la advertencia de que aproximadamente 1 de cada 5 mensajes no-queja se clasifica erróneamente).
- Procesamiento por lotes de históricos de reclamaciones: `route_batch()` permite clasificar grandes volúmenes de tickets archivados para análisis de tendencias, sin coste de API y en hardware modesto.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente y no requerir llamadas externas, es adecuado para datos sensibles de clientes en banca y seguros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Conjunto de evaluacion | Metrica | Nandi | Qwen3.6-35B-A3B zero-shot (aprox. 60x mayor) | Yama zero-shot (mismo tamano de encoder) |
|---|---|---|---|---|
| Publicaciones reales, conjunto ciego (443 filas, etiquetas revisadas por LLM) | Accuracy de categoría | 0,625 | 0,664 | 0,366 |
| Publicaciones reales, conjunto ciego | Top-3 accuracy | 0,813 | No disponible | No disponible |
| Publicaciones reales, conjunto ciego | Macro-F1 de categoría | 0,428 | 0,624 | 0,283 |
| Test sintético (2.985 filas, 13 idiomas, modelo escritor distinto) | Accuracy de categoría | 0,929 | No disponible | No disponible |
| Test sintético | Macro-F1 de categoría | 0,909 | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en FP16 (560 millones de parámetros) para los pesos; en FP32, alrededor de 4,5 GB incluyendo overhead. El repositorio ocupa 2,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es pequeño y no requiere GPUs de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más; también funciona en CPU.
- Opciones de despliegue: transformers con el módulo `router.py` del repositorio, text-embeddings-inference (etiqueta presente en el modelo), y potencialmente ONNX o cuantización a int8 para CPU, aunque no se documentan cuantizaciones específicas.
- Latencia y throughput: no disponible en la información proporcionada; al ser un encoder de 560M, se espera latencia de milisegundos por muestra en GPU y throughput alto en lotes, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (conjunto ciego real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nandi (nandi-grievance-indic) | 560M | 512 tokens | Accuracy 0,625; Top-3 0,813; Macro-F1 0,428 | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B (zero-shot) | Aprox. 35B totales (MoE) | No disponible | Accuracy 0,664; Macro-F1 0,624 | No disponible en la información | No disponible en la información |
| Yama (yama-indic, zero-shot) | Mismo tamaño de encoder | No disponible | Accuracy 0,366; Macro-F1 0,283 | No disponible en la información | Hugging Face (LatentAILabs) |

## Limitaciones y advertencias

- La urgencia es experimental en texto real: solo detecta aproximadamente 1 de cada 4 reclamaciones P1 reales, y 1 de cada 10 si se excluye el acoso de aplicaciones de préstamo. No debe usarse para decidir prioridades sin revisión humana.
- Aproximadamente 1 de cada 5 publicaciones reales que no son reclamaciones se enrutan a una categoría de todos modos, generando falsos positivos.
- El macro-F1 en texto real (0,428) es notablemente inferior al del test sintético (0,909), lo que indica una brecha de generalización entre datos sintéticos y reales, especialmente en categorías poco frecuentes.
- Todos los datos de entrenamiento son sintéticos; el rendimiento en dominios o estilos de escritura no representados puede degradarse.
- La entrada está limitada a 512 tokens; los textos más largos se truncan, lo que puede perder información relevante en reclamaciones extensas.
- El conjunto de test real es mayoritariamente inglés, hindi y hinglish; el rendimiento en las demás lenguas indias no está validado con datos reales.
- Riesgo de sesgos derivado de los datos sintéticos y de las taxonomías regulatorias indias; no se documentan análisis de sesgo.
- Licencia Apache-2.0 permite uso comercial, pero el autor recomienda encarecidamente el uso con humano en el bucle para la categoría y no usar la urgencia de forma autónoma.
- Es una release personal independiente, sin el respaldo de una organización; el soporte y las actualizaciones no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arunp0/nandi-grievance-indic
- Modelo en Hugging Face (organización LatentAILabs): https://huggingface.co/LatentAILabs/nandi-grievance-indic
- Artículo en Towards AI: https://pub.towardsai.net/nandi-carries-every-complaint-to-the-right-desk-open-source-ai-for-indian-languages-743b55c912a2
- Resumen y FAQ: https://latentailabs.github.io/nandi-grievance-routing/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo complementario Yama: https://huggingface.co/LatentAILabs/yama-indic
- Modelo complementario Chitragupta (detector de PII): https://huggingface.co/LatentAILabs/chitragupta-pii-indic
- Canal de YouTube: https://www.youtube.com/@LatentAILabs
- Dataset sintético: LatentAILabs/nandi-grievance-synthetic (referenciado en la model card)
