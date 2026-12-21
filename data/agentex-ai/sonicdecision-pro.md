# agentex-ai/SonicDecision-Pro

## Resumen

SonicDecision-Pro es un modelo de clasificación de texto y enrutamiento de decisiones publicado por agentex-ai dentro de la familia SonicDecision, una línea de tres niveles (Nano, Pro y Ultra) disenada para ejecutarse en local con huella de memoria muy reducida. Pro ocupa 200,17 MiB y se posiciona como la variante intermedia: multilingüe, con multimodalidad nativa y una ventana de contexto de 256K tokens mediante RoPE.

El modelo no es un generador de texto generalista, sino un clasificador calibrado orientado a "System-1 routing": decide si una consulta puede resolverse con cabezales ligeros (expertos residuales ProtoMoE) o si debe escalarse a un LLM de mayor capacidad (System-2). Su relevancia actual reside en que ofrece una alternativa autoalojada y de coste cero frente a APIs cerradas de decisión, con latencias de milisegundos y licencia Apache 2.0.

La arquitectura combina un backbone congelado con adaptadores LoRA, cabezales ProtoMoE activados por similitud de prototipos, calibración de temperatura por nivel y exportación a ONNX en un único fichero autocontenido (`pilot_heads.onnx`, 45,19 MiB). El repositorio se distribuye bajo la librería `sonicdecision` y el pipeline `text-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone congelado + adaptadores LoRA + cabezales ProtoMoE con compuerta de prototipos (`MenuFamiliarityGate`); etiquetas jepa, sadl, proto-moe y lora |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica si es MoE en el sentido estricto; los "expertos" son cabezales residuales de 0,9–2,3 MiB) |
| Longitud de contexto | 256K tokens (RoPE) |
| Tipos de cuantizacion | Q8_0 (expertos y DINOv2 opcional), Q4_g64 en la variante Ultra; el resto no disponible |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (fichero único `pilot_heads.onnx` de 45,19 MiB) |

## Arquitectura y entrenamiento

SonicDecision-Pro sigue un esquema de "System-1" en dos regímenes. Por un lado, un backbone congelado sin adaptadores actúa como respaldo zero-shot cuando la compuerta de familiaridad de prototipos (`MenuFamiliarityGate`) detecta similitud coseno inferior a 0,70. Por otro, seis expertos residuales ProtoMoE enchufables, de entre 0,9 y 2,3 MiB en cuantización Q8_0, se activan cuando la consulta cae dentro del dominio conocido. Los expertos se entrenaron exclusivamente con particiones oficiales de `train` y con datos financieros formales sin solapamiento con `Financial PhraseBank` (85/15 de parada temprana interna), lo que según el autor evita fugas de test, evaluación y OOD.

El modelo incorpora calibración de temperatura por nivel (`T_opt=1,265`, `tau=0,06325`), que reduce la NLL de 0,715 a 0,6937 y el ECE-15 de 0,0671 a 0,0616, con una tasa de selección `sel50=89,96%`. La escalada a System-2 se dispara mediante la señal `needs_escalation=True`, que intercepta el 99,6% de los ítems de `WinoGrande` fuera de capacidad con `p_max < 0,60`. En multimodalidad nativa alcanza 91,0% en CIFAR-10, 71,5% en CIFAR-100 y 91,0% en vídeo. El repositorio incluye además una variante opcional con `DINOv2-small` congelado en Q8_0.

## Capacidades

- Clasificación de texto y enrutamiento de decisiones con probabilidades calibradas por nivel.
- Multilingüe: inglés, chino y cobertura multilingüe adicional.
- Multimodalidad nativa (imagen y vídeo de 4 fotogramas) con resultados de 91,0% en CIFAR-10, 71,5% en CIFAR-100 y 91,0% en vídeo.
- Ventana de contexto de 256K tokens mediante RoPE.
- Escalada automática a un LLM System-2 cuando la confianza cae por debajo del umbral calibrado.
- Compuerta de familiaridad de prototipos con umbral de similitud coseno 0,70 y respaldo zero-shot sobre el backbone congelado.
- Exportación a ONNX en grafo único autocontenido (`pilot_heads.onnx`) con error máximo de `ort_max_err = 2,35e-7` y sin ficheros `.onnx.data` auxiliares.
- Soporte de SDK en cinco lenguajes: Python, Go, TypeScript, Rust y C++.
- No se documenta tool calling ni function calling en la información disponible.

## Casos de uso

- Enrutamiento de consultas en pipelines de atención al cliente: el modelo clasifica la intención y decide si responde un cabezal ligero o escala a un LLM System-2, con latencia P50 de 11,48 ms en A100-80GB y `bs=1`.
- Moderación y clasificación de contenido en producción: con 527,9 QPS a `bs=32` y 200 MiB de huella, puede desplegarse en una sola GPU para filtrar grandes volúmenes de texto multilingüe.
- Análisis de sentimiento financiero: el régimen `fin` alcanza 69,6% en `Financial PhraseBank`, y el régimen zero-shot de la variante Ultra llega al 80,0%, adecuado para monitorizar noticias y redes financieras.
- Clasificación de tickets y consultas bancarias: `Banking77` (3.076 muestras) aparece en la matriz de evaluación del modelo, lo que lo hace apto para enrutar peticiones de soporte bancario.
- Enrutamiento de noticias y taxonomías: `AG News` (7.600 muestras) se evalúa en dominio con 93,1% en Pro, útil para clasificación temática de titulares a gran escala.
- Despliegue en dispositivos edge: la etiqueta `edge-ai` y el tamaño de 200,2 MiB permiten ejecución local sin API, con coste cero frente a los 0,042 USD por millón de tokens de APIs cerradas.
- Detección de casos fuera de dominio con escalada: la señal `needs_escalation=True` intercepta el 99,6% de los ítems de `WinoGrande` fuera de capacidad, lo que sirve como filtro previo a un LLM mayor.
- Clasificación multimodal de imágenes y vídeo en pipelines de inspección: con 91,0% en CIFAR-10 y 91,0% en vídeo de 4 fotogramas, puede usarse para etiquetado rápido en borde.

## Benchmarks y rendimiento

| Benchmark | Regimen | Nano (63,5 MiB) | Pro (200,2 MiB) | Ultra (327,3 MiB) | Jev 1.14 (API ~92 ms) |
|---|---|---|---|---|---|
| GLUE-SST2 (OOD) | Zero-shot | 83,5% | 82,5% | 92,0% | no disponible |
| DBpedia-14 (OOD) | Zero-shot | 77,5% | 88,5% | 93,5% | no disponible |
| GLUE-RTE (OOD) | Zero-shot | 50,0% | 52,0% | 77,5% | no disponible |
| JudgeBench (350) | Zero-shot / S2 | 57,4% (100% → S2) | 58,6% (→ S2) | 54,6% (→ S2) | 78,6–83,8% |
| JevBench (hard) (111) | Zero-shot / Hyb | 34,2% / 82,0% | 33,3% / 82,0% | 29,7% / 82,0% | 87,9–90,0% |
| Financial PhraseBank | Zero-shot / fin | 65,6% | 69,6% | 80,0% (zero-shot) | 77,0% |
| AG News (7.600) | In-domain train | 92,8% | 93,1% | 94,1% | 91,0% (zero-shot) |

Métricas de calibración y latencia de Pro: `T_opt=1,265`, `tau=0,06325`, NLL 0,715 → 0,6937, ECE-15 0,0671 → 0,0616, `sel50=89,96%`; latencia P50 de 11,48 ms y P95 de 11,79 ms con `torch.compile` a `bs=1` (en modo eager, 61,52/63,17 ms), y 527,9 QPS (1,89 ms/consulta) a `bs=32` con RoPE Triton (PR #238). La cabecera del repositorio cita además 83,75% de precisión global y 74,33% OOD para Pro. Los resultados de multimodalidad nativa son 91,0% en CIFAR-10, 71,5% en CIFAR-100 y 91,0% en vídeo.

## Requisitos de hardware

- Huella en disco de 200,2 MiB para Pro (rango de la familia: 63,5–327,3 MiB).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos y los cabezales ONNX de 45,19 MiB, cabe holgadamente en GPUs de consumo.
- GPU de referencia en las mediciones: A100-80GB con caché `Z_C`; las cifras de latencia y throughput corresponden a ese hardware.
- Cabe en GPU de consumo (RTX 4090 y similares) por el tamaño del modelo, aunque no se publican cifras específicas para esas tarjetas.
- Opciones de despliegue: runtime ONNX (grafo único `pilot_heads.onnx`), librería `sonicdecision` y SDK en Python, Go, TypeScript, Rust y C++. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput en A100-80GB: P50 11,48 ms / P95 11,79 ms a `bs=1` con `torch.compile`; 527,9 QPS a `bs=32`.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonicDecision-Nano | 63,5 MiB | no disponible | Clasificación EN+ZH, 82,11% Hyb | Apache 2.0 | Hugging Face |
| SonicDecision-Pro | 200,2 MiB | 256K (RoPE) | Clasificación multilingüe + multimodal, 83,75% | Apache 2.0 | Hugging Face |
| SonicDecision-Ultra | 327,3 MiB | 32K (RoPE) | Clasificación Q4_g64, 85,95% Hyb / 87,67% OOD | Apache 2.0 | Hugging Face |
| Jev 1.14 | API cerrada | no disponible | Decisión generalista, ~92 ms | no disponible | API en la nube |

La comparativa de la model card frente a Jev 1.14 muestra que Pro es inferior en JudgeBench (58,6% frente a 78,6–83,8%) y en JevBench hard en modo híbrido (82,0% frente a 87,9–90,0%), pero superior en `Financial PhraseBank` (69,6% frente a 77,0% de Jev, aunque Ultra llega al 80,0% en zero-shot) y en `AG News` (93,1% frente a 91,0%). La ventaja de Pro es el coste cero por token y la latencia de milisegundos frente a los ~92 ms de Jev. No se dispone de comparativas con otros clasificadores de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse con datos financieros y de noticias, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: el modelo es un clasificador, no un generador, por lo que el riesgo se traslada a falsos positivos en la clasificación y a decisiones de enrutamiento erróneas.
- Limitaciones de idioma: la cobertura declarada es inglés, chino y multilingüe, pero los benchmarks publicados son mayoritariamente en inglés; el rendimiento en otros idiomas no está cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantía; no se documentan cláusulas adicionales.
- Caveats para producción: las cifras de latencia y throughput se midieron en A100-80GB con caché `Z_C`; en hardware inferior el rendimiento puede degradarse. Los resultados "Hyb" dependen de los expertos ProtoMoE entrenados en dominio y no deben compararse directamente con los resultados zero-shot. La escalada a System-2 requiere integrar un LLM externo. El repositorio muestra 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/agentex-ai/SonicDecision-Pro
- Modelo Nano: https://huggingface.co/agentex-ai/SonicDecision-Nano
- Modelo Ultra: https://huggingface.co/agentex-ai/SonicDecision-Ultra
- GitHub y SDKs: https://github.com/agentex-ai/SonicDecision
- README en chino: https://huggingface.co/agentex-ai/SonicDecision-Pro/blob/main/README_zh.md
- Pull request RoPE Triton citado: PR #238 del repositorio GitHub de SonicDecision
