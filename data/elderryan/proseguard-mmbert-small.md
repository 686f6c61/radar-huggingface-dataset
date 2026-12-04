# ElderRyan/ProseGuard-mmBERT-small

## Resumen

ProseGuard-mmBERT-small es un detector multilingue de texto generado por IA y un localizador de autoria mixta (span locator) desarrollado por ElderRyan. Se construye mediante destilacion de conocimiento sobre el encoder preentrenado jhu-clsp/mmBERT-small (Marone et al., 2025, arXiv:2509.06888), un transformer tipo ModernBERT de 141 millones de parametros y vocabulario de 256.000 tokens. El modelo resuelve dos tareas complementarias: clasificar un documento en tres clases (humano, asistido por IA o nativo de IA) y localizar a nivel de token las inserciones de IA dentro de manuscritos humanos largos.

Su relevancia actual radica en que combina contexto de hasta 8.192 tokens con un despliegue muy flexible: pesos FP32 en SafeTensors (538 MB), ONNX INT8 de vocabulario completo (136 MB) y una edicion web Q4 de 51,8 MB que se ejecuta integramente en el navegador mediante WebAssembly SIMD y WebGPU, sin enviar datos a ningun servidor. Está pensado para deteccion de texto IA en entornos editoriales, academicos y de integridad de contenido, con un enfasis explicito en la reduccion de falsos positivos sobre prosa humana tecnica y de autores no angloparlantes.

La licencia es MIT y el modelo se distribuye bajo la libreria transformers con pipeline de text-classification. Los idiomas declarados son ingles, chino, japones y multilingue en general, heredados del encoder base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base mmBERT-small), con cabeceras multi-tarea: pooling triple (atencion aprendida, saliencia de token y media), cabecera de span por token y ventana deslizante de 64 tokens |
| Parametros totales | 141.013.254 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8.192 tokens |
| Tipos de cuantizacion | FP32 (SafeTensors), INT8 (ONNX vocabulario completo), Q4 con MatMulNBits y Gather UINT8 (edicion web) |
| Idiomas soportados | en, zh, ja, multilingual |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model_int8.onnx, model_web_q4.onnx), artefactos web (vocab_remap_u16.bin, calibration.json) |

## Arquitectura y entrenamiento

El modelo parte del encoder mmBERT-small, un transformer bidireccional de estilo ModernBERT con 141 millones de parametros y un vocabulario multilingue de 256.000 tokens. Sobre esa base se anaden tres cabeceras: una clasificacion de documento en tres vias (P(Humano), P(Asistido por IA), P(Nativo de IA)) que fusiona pooling por atencion, pooling por saliencia de token y pooling medio, junto a una puntuacion continua de intensidad de edicion e en [0,1]; una cabecera a nivel de token que produce probabilidades de IA por token; y una ventana deslizante de 64 tokens que calcula la puntuacion maxima de ventana para detectar inserciones localizadas de IA en manuscritos humanos largos.

El entrenamiento emplea destilacion de conocimiento desde ElderRyan/ProseGuard-mmBERT-base con perdidas KL multi-cabecera y MSE a nivel de token. Los datos proceden de corpus multilingues con licencias comercialmente limpias (MIT, Apache-2.0, CC-BY-SA) y aplican SpanMix en linea (empalme de parrafos para simular autoria mixta), tecnicas de de-shortcutting de formato y penalizaciones asimetricas de falsos positivos de 12x sobre prosa humana academica y tecnica dificil. Los conjuntos AIGC-text-bank y WildAI (licencia NC) se excluyeron estrictamente de los gradientes y se usaron solo como tests out-of-distribution cerrados.

## Capacidades

- Deteccion de texto generado por IA a nivel de documento con salida de tres clases (humano, asistido por IA, nativo de IA) y puntuacion combinada.
- Localizacion de spans de autoria mixta a nivel de token y por ventana deslizante de 64 tokens, para identificar inserciones de IA dentro de textos humanos.
- Puntuacion continua de intensidad de edicion (edicion, pulido o reescritura parcial).
- Capacidades multilingues en ingles, chino, japones y cobertura multilingue general del encoder base.
- Ejecucion 100% en cliente: edicion web WASM SIMD y WebGPU con vocabulario compactado sin perdida de 65.536 tokens para EN/ZH/JA.
- Soporte de despliegue en ONNX Runtime sin dependencia de PyTorch, y en PyTorch con SafeTensors.
- No es un modelo generativo: no soporta tool calling, function calling ni razonamiento multi-paso; es un clasificador.

## Casos de uso

- Moderacion de contenido editorial: clasificar articulos enviados a una publicacion y marcar los que presentan alta probabilidad de generacion nativa por IA, usando la salida de tres clases y el umbral calibrado por temperature y window_blend.
- Integridad academica: analizar manuscritos y tesis para detectar secciones insertadas por IA manteniendo el resto del texto humano, gracias a la cabecera de span por token y a la ventana deslizante de 64 tokens.
- Deteccion de autoria mixta en revision por pares: localizar parrafos pulidos o reescritos con IA en articulos cientificos, con la puntuacion de intensidad de edicion como indicador de intervencion.
- Verificacion en el navegador para plataformas de escritura: desplegar la edicion web Q4 (51,8 MB) en un editor online para que el texto del usuario nunca salga del cliente, cumpliendo requisitos de privacidad.
- Analisis de contenido en chino y japones: usar el modelo en flujos de moderacion para plataformas asiaticas, con los resultados reportados en NLPCC-2025, C-ReD y AnxForever.
- Deteccion de parafraseo adversarial: filtrar textos que han pasado por ataques de parafraseo o reescritura, apoyandose en los resultados de RAID + MAGE en ingles.
- Auditoria de corpus para entrenamiento: revisar grandes colecciones de datos antes de usarlas para entrenar modelos, descartando documentos con alta probabilidad de ser generados por IA.

## Benchmarks y rendimiento

Resultados publicados en la model card. Los conjuntos con licencia NC se usaron solo como tests out-of-distribution cerrados.

| Benchmark | Tarea y cobertura | ProseGuard-ML (679 KB WASM) | ProseGuard-mmBERT-small (51,8 MB Web Q4) | ProseGuard-mmBERT-base (295,9 MB INT8) |
|---|---|---|---|---|
| OOD-2026 (N=700) | Zero-shot LLMs frontera 2026 + humano pre-2022 (AUROC / TPR@1%FPR / TPR@0,1%FPR) | 0,9098 / 39,3% / 25,0% | 0,9832 / 76,8% / 71,4% | 0,9987 / 100,0% / 33,9% |
| OOD-2026 ESL fairness | FPR sobre 183 papers biomedicos PMC no angloparlantes (@1%FPR) | 1,09% (2/183) | 0,00% (0/183) | 0,55% (1/183) |
| NLPCC-2025 ZH | Zero-shot DeepSeek-V3 + ataques adversariales (AUROC / TPR@1%FPR) | 0,9647 / 58,3% | 0,9840 / 75,5% | 0,9922 / 90,3% |
| C-ReD ZH | 5 generos x 9 LLMs incl. DeepSeek-R1/V3, Qwen3 (AUROC / TPR@1%FPR) | 0,9985 / 97,1% | 0,9990 / 96,8% | 0,9989 / 97,5% |
| AnxForever ZH | Puro + continuacion/reescritura/pulido (AUROC / TPR@1%FPR / recall en pulido) | 0,9800 / 79,8% / 59,9% | 0,9845 / 83,6% / 72,7% | 0,9847 / 75,5% / 74,2% |
| RAID + MAGE EN | 12 ataques adversariales + parafraseo OOD (AUROC / TPR@1%FPR) | 0,8272 / 44,5% | 0,8975 / 53,9% | 0,8621 / 50,7% |

## Requisitos de hardware

- Inferencia FP32 en PyTorch: el fichero SafeTensors ocupa 538 MB; se recomienda al menos 2 GB de VRAM o RAM para cargar el modelo y procesar lotes pequenos.
- Inferencia ONNX INT8: 136 MB de pesos; ejecutable en CPU sin GPU, con memoria muy reducida.
- Edicion web Q4: 51,8 MB en crudo (45,1 MiB gzip); funciona en navegadores con WASM SIMD o WebGPU, sin GPU dedicada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para FP32; para INT8 basta CPU. No se requieren A100 ni H100.
- Despliegue: ONNX Runtime (CPUExecutionProvider, CoreML), PyTorch con SafeTensors, y worker web (web/proseguard_web_worker.mjs) sobre almacenamiento estatico con CORS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Rendimiento destacado |
|---|---|---|---|---|---|
| ProseGuard-mmBERT-small | 141 M | 8.192 tokens | MIT | SafeTensors, ONNX INT8, Q4 web | OOD-2026 AUROC 0,9832; TPR@1%FPR 76,8% |
| ProseGuard-mmBERT-base | no disponible | no disponible | no disponible | ONNX INT8 (295,9 MB) | OOD-2026 AUROC 0,9987; TPR@1%FPR 100,0% |
| ProseGuard-ML | no disponible | no disponible | no disponible | WASM (679 KB) | OOD-2026 AUROC 0,9098; TPR@1%FPR 39,3% |

No se dispone de datos de otros detectores de texto IA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no puede usarse para generacion de texto, codigo ni razonamiento.
- Riesgo de falsos positivos sobre prosa humana muy formulaica o tecnica, aunque el entrenamiento aplica penalizaciones asimetricas de 12x para mitigarlo.
- Riesgo de falsos negativos ante ataques adversariales fuertes de parafraseo: el TPR@1%FPR en RAID + MAGE EN es del 53,9%, notablemente inferior al de otros dominios.
- La cobertura idiomatica declarada se limita a en, zh, ja y multilingue general; el rendimiento en otras lenguas no esta documentado.
- El contexto maximo es de 8.192 tokens; textos mas largos requieren truncado o segmentacion, lo que puede afectar a la deteccion de spans.
- La calibracion depende de calibration.json (temperature y window_blend); un uso sin esa calibracion puede desviar las probabilidades.
- La licencia MIT permite uso comercial, pero el autor exige citar el paper de mmBERT y el propio ProseGuard.
- No se han publicado datos de latencia ni throughput, por lo que el dimensionamiento en produccion debe medirse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElderRyan/ProseGuard-mmBERT-small
- Encoder base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo profesor: https://huggingface.co/ElderRyan/ProseGuard-mmBERT-base
- Paper de mmBERT: https://arxiv.org/abs/2509.06888
