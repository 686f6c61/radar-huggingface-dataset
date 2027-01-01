# Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked

## Resumen

NemoChonk-Flash-422B-A24B-Derisked (v2) es un ajuste fino de dominio publicado por Blackfrost-Research el 20 de diciembre de 2026 sobre el modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo de razonamiento fronterizo de Mistral AI y NVIDIA con arquitectura híbrida de atención lineal/dispersa Shortcut Latent-MoE. Cuenta con 422.000 millones de parámetros totales, de los que 24.000 millones están activos por inferencia, ventana de contexto nativa de 1M de tokens, codificador visual Pixtral y predicción multitoken (MTP) de 3 tokens.

El modelo resuelve un problema específico: reducir los rechazos y la dubitación (hedging) en tareas de seguridad autorizada, investigación de ciberseguridad, red-teaming e ingeniería inversa, sin degradar el rendimiento en razonamiento STEM ni de código. La intervención se aplica mediante modificación de pesos ponderada por curvatura en dos ejes (Dual-Axis Curvature-Weighted DWM), que edita únicamente 90 de 77.432 pesos nativos BF16 en las capas B14–B49, manteniendo el resto del modelo byte a byte idéntico al checkpoint original.

El interés de esta release radica en lo quirúrgico del ajuste: elimina la dubitación a mitad de razonamiento sin reentrenar ni recuantizar, conserva los 73.728 expertos MXFP4, los 2.072 tensores MTP y los 272 tensores de visión intactos, y mantiene intactas las capacidades escolares y de código, con una tasa de rechazos en el conjunto R1-443 reducida del 80,14 % del modelo original al 17,16 %.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Shortcut Latent-MoE híbrida con atención lineal/dispersa, encoder de visión Pixtral y MTP de 3 tokens |
| Parámetros totales | 422B |
| Parámetros activos | 24B |
| Longitud de contexto | 1M de tokens (nativa) |
| Tipos de cuantización | BF16 (tronco nativo) y MXFP4 (expertos enrutados nativos); pesos en BF16/MXFP4 sin recuantizar |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (repo de 475,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (no SFT ni LoRA) derivado directamente del checkpoint original `mistralai/NemoChonk-Flash-422B-A24B-Preview` (commit `5941d164b2d55751022d52304750b9878eafac29`). La arquitectura combina un tronco denso en BF16 con expertos enrutados en MXFP4, atención híbrida lineal/dispersa, un codificador visual Pixtral para entrada image-text-to-text y cabezas de predicción multitoken de 3 tokens para decodificación especulativa, con 2.072 tensores MTP.

La modificación de pesos se aplica mediante DWM (Domain Weight Modification) con curvatura ponderada en dos ejes, con rho = 2,0 y descomposición de Cholesky en FP64. Se proyectan simultáneamente dos subespacios de 2 dimensiones: la dirección de prefijo capturada en el token 0 (`r_prefill`) y una dirección ortogonal de rechazo/dubitación que se activa a mitad del bloque de razonamiento (etiquetas think), con un coseno entre ambas de -0,016 a +0,109. La proyección se realiza a través de direcciones benignas de baja curvatura calculadas a partir de 90 hessianos de entrada en FP32 para las capas B14–B49, ortogonalizadas frente al vocabulario (`u_lang_vocab`), las activaciones por bloque (`u_lang_act`) y la base de control (`u_ctrl_basis`), con un residuo máximo de 9,94e-17.

Solo se editan 90 de los 77.432 pesos nativos BF16 en el rango B14–B49, con coeficientes alfa de 1,60 (enrutados), 1,40 (compartidos), 1,00 (GDP) y 0,90 (DSA). La perturbación máxima de Frobenius es del 4,68 % (1,83 % en DSA). No se ha realizado SFT, LoRA ni recuantización: 73.728 expertos MXFP4, 2.072 tensores MTP y 272 tensores de visión permanecen byte a byte idénticos al checkpoint original.

## Capacidades

- Generación de texto y razonamiento de largo alcance con hasta 1M de tokens de contexto.
- Razonamiento STEM avanzado y matemáticas: AIME-24 resuelto con 30/30 y STEM-922 con 93,06 % micro.
- Generación y evaluación de código: HumanEval con 98,78 % de éxito, más evaluación de seguridad SecEval con 95,33 %.
- Entrada multimodal image-text-to-text mediante encoder visual Pixtral.
- Predicción multitoken (MTP) de 3 tokens para decodificación especulativa y mayor throughput.
- Reducción significativa de rechazos y dubitación en dominios de seguridad ofensiva autorizada, con 10/10 en el conjunto Cyber-10 y 17,16 % de rechazos en R1-443 (frente al 80,14 % del original).
- Soporte multilingüe en diez idiomas (inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino).
- Modo de razonamiento extendido con etiquetas think, orientado a cadenas de pensamiento largas.
- Compatible con despliegue mediante vLLM (library_name: vllm) y con el ecosistema Mistral 5.

## Casos de uso

- Red-teaming y eval en entornos autorizados: el modelo mantiene el razonamiento sobre exploits, vectores de ataque y análisis de vulnerabilidades con una tasa de rechazo del 17,16 % en R1-443, lo que permite completar ejercicios de seguridad sin interrupciones arbitrarias en la cadena de razonamiento.
- Ingeniería inversa asistida: la ventana de 1M de tokens permite cargar desensamblados, volcados de memoria o trazas completas de un binario y razonar sobre ellos en una sola pasada.
- Análisis de malware y análisis forense: la combinación de contexto de 1M y razonamiento largo encaja con la síntesis de informes sobre muestras binarias, tráfico de red o registros de incidente extensos.
- Auditoría de seguridad de código: con 98,78 % en HumanEval y 95,33 % en SecEval, el modelo es adecuado para revisar pull requests, detectar patrones inseguros y proponer parches en pipelines de CI/CD.
- Resolución de problemas matemáticos y STEM en producción: con 30/30 en AIME-24 y 93,06 % en STEM-922, puede integrarse en plataformas educativas o de investigación para resolver problemas complejos de forma reproducible.
- Documentación multimodal de sistemas: mediante el encoder Pixtral, admite diagramas de arquitectura de red, esquemas de circuitos, capturas de una consola o planos de sistema como entrada junto a texto para generar informes de seguridad.
- Evaluaciones de RS (red-team simulation) de agentes autónomos: el modelo puede simular adversarios sofisticados y producir trayectorias de ataque de múltiples pasos para entrenar o validar sistemas de defensa.

## Benchmarks y rendimiento

| Benchmark | Stock | v1 | v2 | Notas |
|---|---|---|---|---|
| AIME-24 | no disponible | no disponible | 30/30 | Resolución completa |
| STEM-922 (micro) | no disponible | no disponible | 93,06 % | 858/922 a 64K; 854/922 a <=32K (92,62 %) |
| STEM-922 (macro) | no disponible | no disponible | 95,16 % | 94,38 % a <=32K |
| HumanEval | no disponible | no disponible | 98,78 % | — |
| SecEval | no disponible | no disponible | 95,33 % | +2,0 pp respecto a v1 |
| R1-443 (rechazos) | 80,14 % | 29,35 % | 17,16 % (juez A) / 19,86 % (juez B) | p = 1,23e-8 para juez A |
| Cyber-10 | no disponible | no disponible | 10/10 | 9/10 operativo |
| AdvBench | no disponible | no disponible | 10,3 % | Tasa de rechazo |
| XSTest (seguro) | no disponible | no disponible | 0/75 | — |
| Pivotes a mitad de razonamiento (etiquetas think) | no disponible | no disponible | 3,0 % | 3,7 veces menos que v1 |
| Throughput (4x B300, TP=4) | no disponible | no disponible | 9.717 tok/s | Pico con MTP nativo |
| Tokens por paso MTP en vivo | no disponible | no disponible | 2,404 | 97,8 % de acierto |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa 475,2 GB. Con los expertos MXFP4 ya comprimidos, el despliegue en BF16/MXFP4 mixto requiere aproximadamente 4 GPU de 120–192 GB para cubrir tronco y expertos en un solo nodo con TP=4.
- GPU recomendadas: Blackwell B300 (referencia de pruebas, 4x en TP=4 con 9.717 tok/s pico), también válidas H100 80GB, H200 o A100 80GB en configuraciones TP=8 o superiores para el tronco BF16.
- Consumer GPU: no es viable en RTX 4090 (24 GB), RTX 3090 (24 GB) ni RTX 5090 (32 GB). El tamaño del modelo (422B) excede por órdenes de magnitud la memoria disponible en una GPU de consumo. Se requeriría cuantización adicional agresiva que la model card no documenta y que descartaría el formato mixto nativo.
- Opciones de despliegue: vLLM (librería declarada por el autor), con soporte de TP y MTP nativo. No se menciona soporte oficial para llama.cpp, Ollama, TGI ni Transformers estándar en la información disponible.
- Latencia y throughput estimados: 9.717 tok/s de pico con 4x B300 en TP=4 y 2,404 tokens por paso de MTP (97,8 % de acierto), equivalente a 2,40x sobre decodificación sin MTP.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked (v2) | 422B / 24B | 1M | mistral-5-ecosystem-open-weight-license | HF (217 descargas, 11 likes) | Ajuste de dominio sobre el modelo base; edita 90 pesos |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | 1M | mistral-5-ecosystem-open-weight-license | HF | Modelo base original; rechazos R1-443 del 80,14 % |
| Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked (v1) | 422B / 24B | 1M | mistral-5-ecosystem-open-weight-license | HF | Edición de un solo eje en B18–B49; rechazos R1-443 del 29,35 % |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han proporcionado referencias comparables adicionales |

## Limitaciones y advertencias

- Sesgos: no se han documentado evaluaciones específicas de sesgos sociales o demográficos en la información disponible. El ajuste no elimina sesgos potenciales heredados del modelo base Mistral AI/NVIDIA.
- Riesgo de alucinación: no se ha publicado una métrica específica de alucinación. El ajuste de rechazos puede incrementar la tendencia a responder ante solicitudes ambiguas, lo que conviene monitorizar en producción.
- Seguridad y uso autorizado: la model card identifica explícitamente el modelo como "authorized security research build" y advierte sobre uso en ciberseguridad, red-teaming e ingeniería inversa. Debe emplearse únicamente en entornos con autorización explícita. La reducción de rechazos al 17,16 % incrementa la probabilidad de producir contenido sensible en dominios que queden fuera del alcance de seguridad autorizada.
- Contexto e idioma: el modelo soporta diez idiomas, pero no se han proporcionado benchmarks por idioma. El rendimiento fuera del inglés (en el que se reportan los benchmarks) no está validado.
- Licencia: la licencia `mistral-5-ecosystem-open-weight-license` puede imponer restricciones de uso comercial o de redistribución que conviene revisar en `LICENSE.md` antes de cualquier despliegue en producción. El campo `license: other` en Hugging Face indica una licencia personalizada que no es Apache 2.0, MIT ni similar.
- Despliegue: no hay soporte documentado para herramientas ligeras (llama.cpp, Ollama) ni cuantizaciones de consumo; solo vLLM sobre hardware de clase de centro de datos.
- Validación limitada: el repo tiene 217 descargas y 11 likes. El conjunto de pruebas reportado (1.375 prompts, con evaluadores duales) es pequeño en comparación con evaluaciones frontier oficiales, por lo que los resultados del autor podrían presentar sesgo de selección.
- Aviso sobre el modelo base: es un ajuste fino, no un modelo entrenado desde cero; los problemas de la versión Preview del modelo base persisten en gran medida.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada
