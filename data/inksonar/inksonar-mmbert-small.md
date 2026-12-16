# InkSonar/inksonar-mmbert-small

## Resumen

InkSonar mmbert-small v2 es un clasificador multilingüe de detección de texto generado por IA, desarrollado por InkSonar a partir del modelo base ElderRyan/proseguard, que a su vez deriva de jhu-clsp/mmBERT-small. Con 140 millones de parámetros, el modelo resuelve un problema específico: distinguir prosa humana de texto producido por modelos frontera de 2026 (Gemini 2.5, Claude 4.5-5.5, GPT-4.1-6, DeepSeek, Qwen 3) y de texto reescrito mediante herramientas comerciales de "humanización" (phrasly, stealthgpt, writehuman, entre otras).

Su relevancia actual reside en dos factores. Primero, incorpora detección adversarial de humanizadores comerciales, un vector de evasión que degrada gravemente los detectores convencionales (el modelo upstream cae a 0,7704 de ROC-AUC frente a humanizadores, mientras esta versión alcanza 0,9503). Segundo, se distribuye en formatos ONNX optimizados para ejecución local: una versión INT8 de 135,5 MB para servidor/escritorio y una versión Q4 de 51,7 MB que corre íntegramente en el navegador vía WebGPU/WASM sin subir datos a ningún servidor.

El modelo cubre cuatro idiomas con paridad nativa (inglés, español, portugués brasileño y chino) y devuelve cuatro salidas en un único forward pass: clasificación de tres vías (humano, asistido por IA, nativo de IA), ratio continuo de intervención de IA, probabilidades por token para localización de spans y probabilidad máxima en ventana deslizante de 64 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-small) con cabeza de clasificación de 4 salidas |
| Parametros totales | 140 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinámico (ONNX, 135,5 MB) y Q4 con MatMulNBits + INT8 Gather (ONNX WebGPU/WASM, 51,7 MB) |
| Idiomas soportados | Inglés (en), español (es), portugués (pt), chino (zh), multilingüe |
| Licencia | MIT |
| Formato de pesos | ONNX (model_int8.onnx, model_web_q4.onnx), PyTorch (modeling_proseguard.py), config.json, tokenizer.json |
| Vocabulario | 256.000 tokens (tokenizer completo); tabla de compactación uint16 de 65.536 entradas para la versión web |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT de 140 M de parámetros, y se afina sobre ElderRyan/proseguard, que aporta la firma de cuatro salidas (logits_3way, edit_pred, token_probs, window_max_prob). Sobre esa base, InkSonar aplica destilación de conocimiento en línea desde su profesor mmbert-base v2 (307 M de parámetros) con regularización L2-SP desacoplada anti-olvido. El entrenamiento combina reescrituras de humanizadores comerciales (con separación estricta por artículos y tres herramientas retenidas al 100% para prueba ciega zero-shot) y reescrituras adversariales multiestilo de LLM.

Los datos multilingües se construyen con corpus paralelos 1 a 1 del mismo artículo (humano frente a LLM moderno) en inglés, español, portugués brasileño y chino, complementados con anclas de calibración en espacio de logits por idioma (calibration.json para INT8 y web/calibration_web_q4.json para la versión web). La compactación de vocabulario de la versión Q4 reduce 256.000 tokens a 65.536 con cobertura ponderada por idioma del 97,9% en inglés, 97,1% en español, 97,1% en portugués y 98,3% en chino, mediante una tabla de remapeo uint16 de 512.000 bytes.

## Capacidades

- Detección de texto generado por IA con clasificación de tres vías: humano, asistido por IA y nativo de IA.
- Detección adversarial de humanizadores comerciales, con mejora de 33,3 puntos porcentuales en TPR@1%FPR frente al modelo upstream.
- Estimación continua del ratio de intervención de IA en el documento (edit_pred en [0, 1]).
- Localización de spans a nivel de oración y token mediante token_probs y ventana deslizante de 64 tokens (window_max_prob).
- Soporte multilingüe nativo con paridad en inglés, español, portugués brasileño y chino.
- Calibración por idioma en espacio de logits para reducir falsos positivos en textos humanos no anglófonos.
- Inferencia local en navegador mediante WebGPU y WASM SIMD, sin subida de datos.
- Compatible con text-embeddings-inference y endpoints compatibles (según etiquetas del repositorio).
- No soporta generación de texto, tool calling, agentes ni visión: es un clasificador, no un modelo generativo.

## Casos de uso

- Moderación de contenido en plataformas editoriales: el modelo clasifica artículos o envíos como humanos, asistidos o nativos de IA con cuatro salidas en un solo forward pass, permitiendo políticas editoriales diferenciadas por nivel de intervención.
- Detección en el navegador sin fuga de datos: la versión Q4 de 51,7 MB se ejecuta con WebGPU/WASM en el cliente, lo que permite ofrecer detección de IA en editores web o extensiones sin enviar el texto a servidores externos, relevante para documentos confidenciales o académicos.
- Verificación de autoría en publicaciones académicas: la localización de spans por oración (ROC-AUC de 0,8888 en INT8 y 0,8913 en Q4) permite señalar qué párrafos concretos muestran intervención de IA en manuscritos híbridos, con un error absoluto medio de ratio de IA de 0,1349.
- Control de integridad en evaluaciones y trabajos estudiantiles: la detección de humanizadores comerciales (ROC-AUC de 0,9503 frente a 17 herramientas, y 0,8783 en prueba ciega zero-shot con tres herramientas no vistas) cubre el caso de estudiantes que reescriben texto de IA para evadir detectores.
- Filtrado de contenido sintético en curación de datasets: el modelo puede etiquetar grandes volúmenes de documentos para excluir texto generado por IA antes de entrenar otros modelos, con latencia p50 de 156,6 ms por documento en CPU con INT8.
- Análisis de contenido multilingüe en redacciones y agencias: con paridad en español, portugués y chino (ROC-AUC de 1,0000 en español, 0,9822 en portugués y 0,9775 en chino), un único modelo cubre flujos editoriales en varios idiomas sin desplegar detectores separados.
- Auditoría de contenido biomédico no anglófono: el modelo mantiene 0,0% de falsos positivos sobre humanos al umbral >=65% en artículos PMC no anglófonos, lo que lo hace apto para revisar literatura científica sin penalizar a autores no nativos.

## Benchmarks y rendimiento

Evaluación sobre suite multilingüe sin fuga de datos (440 documentos), con calibración estándar y umbral >=65% para la banda "Probablemente IA". Tres humanizadores comerciales (phrasly, stealthgpt, writehuman) se excluyeron al 100% del entrenamiento como prueba ciega zero-shot.

| Suite | Metrica | Upstream mmbert-small (L1) | InkSonar small INT8 (v2) | InkSonar small_web_q4 (51,7 MB) |
|---|---|---|---|---|
| EN humano vs. IA frontera 2026 | ROC-AUC | 0,9843 | 0,9931 | 0,9673 |
| EN humano vs. IA frontera 2026 | TPR @ 1% FPR | 73,3% | 86,7% | 73,3% |
| EN estricto no visto vs. IA frontera | ROC-AUC | 0,9867 | 0,9967 | 0,9759 |
| EN humano vs. humanizadores comerciales (17) | ROC-AUC | 0,7704 | 0,9503 | 0,8386 |
| EN humano vs. humanizadores comerciales (17) | TPR @ 1% FPR | 20,0% | 53,3% | 28,3% |
| Prueba ciega 3 humanizadores zero-shot | ROC-AUC | — | 0,8783 | 0,7388 |
| Español humano vs. IA | ROC-AUC / TPR@1% | 0,9928 / 90,0% | 1,0000 / 100,0% | 0,9883 / 93,3% |
| Español | FPR humano @ >=65% | 0,0% | 0,0% | 0,0% |
| Portugués humano vs. IA | ROC-AUC / TPR@1% | 0,9639 / 43,3% | 0,9822 / 73,3% | 0,9583 / 73,3% |
| Portugués | FPR humano @ >=65% | 3,3% | 0,0% | 0,0% |
| Chino humano vs. IA | ROC-AUC / Rec@65% | 0,8350 / 40,0% | 0,9775 / 90,0% | 0,9625 / 70,0% |
| Artículos biomédicos no anglófonos (PMC) | FPR humano @ >=65% | 0,0% | 0,0% | 0,0% |
| Humano limpio EN (wiki/literatura/académico) | FPR humano @ >=65% | 6,7% | 1,7% | 0,0% |
| Localización de spans en autoría híbrida | ROC-AUC por oración | 0,8764 | 0,8888 | 0,8913 |
| Localización de spans en autoría híbrida | MAE documento vs. ratio real | 0,1759 | 0,1349 | 0,1889 |
| Latencia CPU (p50 / p95) | Milisegundos | 511 / 1746 | 156,6 / 448,1 | 166,6 / 503,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo INT8 ocupa 135,5 MB en disco; la versión Q4 ocupa 51,7 MB. Con 140 M de parámetros, la inferencia en CPU no requiere GPU y el consumo de memoria en GPU es inferior a 1 GB en ambos formatos.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome/Edge en Windows, macOS, Android) para la versión Q4 en navegador. Para servidor, CPU moderna es suficiente; GPU opcional para mayor throughput.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas con WebGPU) y en CPU sin aceleración.
- Opciones de despliegue: onnxruntime (Python, servidor/escritorio), WebGPU/WASM SIMD en navegador, text-embeddings-inference y endpoints compatibles según etiquetas del repositorio. No hay pesos GGUF ni soporte nativo de llama.cpp u Ollama.
- Latencia y throughput estimados: p50 de 156,6 ms y p95 de 448,1 ms en CPU con INT8; p50 de 166,6 ms y p95 de 503,4 ms en CPU con la versión web Q4. El modelo upstream tenía p50 de 511 ms y p95 de 1746 ms, por lo que la versión INT8 es aproximadamente 3,3 veces más rápida en mediana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion humanizadores (ROC-AUC) | Multilingue | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| InkSonar mmbert-small v2 (INT8) | 140 M | No disponible | 0,9503 (17 herramientas) / 0,8783 (zero-shot) | en, es, pt, zh | MIT | Hugging Face, ONNX |
| Upstream mmbert-small (L1) | 140 M | No disponible | 0,7704 (17 herramientas) | en, es, pt, zh | No disponible | Hugging Face |
| InkSonar mmbert-base (profesor, nube) | 307 M | No disponible | No disponible en la informacion | en, es, pt, zh | No disponible | Solo nube en inksonar.com |
| ElderRyan/proseguard | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa directa más relevante es con el modelo upstream mmbert-small: la versión de InkSonar mejora la detección de humanizadores comerciales en 17,99 puntos de ROC-AUC y reduce la latencia p50 de 511 ms a 156,6 ms en CPU. El profesor mmbert-base (307 M) se ofrece solo como servicio en la nube para máxima precisión en prosa muy humanizada, ensayos académicos de hablantes no nativos y manuscritos largos.

## Limitaciones y advertencias

- Riesgo de falsos positivos en textos humanos muy editados o con estilo muy formal: aunque el FPR en humano limpio en inglés baja al 1,7% (INT8) y 0,0% (Q4), la detección de humanizadores en prueba ciega zero-shot (0,8783 de ROC-AUC) deja margen de error en herramientas no vistas durante el entrenamiento.
- La versión web Q4 pierde precisión frente a INT8 en detección de humanizadores (0,8386 frente a 0,9503 de ROC-AUC) y en TPR@1%FPR (28,3% frente a 53,3%); para uso crítico se recomienda la versión INT8 en servidor.
- El modelo es un clasificador, no un generador: no puede explicar sus decisiones más allá de las probabilidades por token y la ventana deslizante; las etiquetas son indicios estadísticos, no pruebas de autoría.
- La longitud de contexto no está documentada en la información disponible; la ventana deslizante de 64 tokens sugiere un diseño para documentos de longitud moderada, pero no se especifica el máximo.
- Cobertura lingüística limitada a cuatro idiomas (en, es, pt, zh); el rendimiento en otros idiomas no está evaluado y podría degradarse.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base ElderRyan/proseguard y jhu-clsp/mmBERT-small tienen sus propias licencias que conviene verificar antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; la validación independiente por la comunidad es inexistente.
- Los benchmarks proceden del propio autor (InkSonar) y no han sido replicados por terceros; la suite de evaluación de 440 documentos es pequeña para conclusiones robustas por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/InkSonar/inksonar-mmbert-small
- Sitio del autor: https://inksonar.com
- Modelo base: https://huggingface.co/ElderRyan/proseguard
- Modelo base original: https://huggingface.co/jhu-clsp/mmBERT-small
