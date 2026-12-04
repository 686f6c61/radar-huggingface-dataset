# ElderRyan/proseguard

## Resumen

ProseGuard es una suite de deteccion de texto generado o editado por IA, desarrollada por ElderRyan, que cubre ingles, chino simplificado y tradicional, y japones. Se distribuye en un unico repositorio de Hugging Face con tres niveles progresivos: un motor estadistico en Rust compilado a WebAssembly de 679 KiB sin dependencias, un verificador neuronal destilado basado en mmBERT-small con cabezas multiples, y un verificador maestro de 22 capas basado en mmBERT-base.

El modelo resuelve el problema de distinguir texto humano de texto producido o retocado por modelos de lenguaje de ultima generacion, incluyendo ataques adversariales, parafraseo, reescritura y pulido estilistico. La propuesta es relevante porque combina despliegue en el navegador (WebGPU y WebAssembly) con inferencia en servidor, y porque incorpora evaluacion explicita de sesgo contra autores no nativos de habla inglesa (ESL fairness).

Tecnicamente se apoya en la familia mmBERT (Marone et al., 2025) mediante destilacion de conocimiento, con ventanas de hasta 8.192 tokens y un pipeline de clasificacion de tres vias (humano, IA, IA editada). La licencia es MIT y el repositorio ocupa 2,4 GB, aunque el autor documenta descargas selectivas por nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT) con cabezas multiples de clasificacion; nivel 1 es un motor estadistico + LightGBM compilado a WASM |
| Parametros totales | no disponible (mmBERT-small y mmBERT-base como modelos base; no se detalla el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8.192 tokens en los verificadores neuronales; 2.048 tokens en el ejemplo de inferencia ONNX |
| Tipos de cuantizacion | FP32 (safetensors), INT8 (ONNX), Q4 (paquete web WASM/WebGPU) |
| Idiomas soportados | ingles, chino simplificado, chino tradicional, japones, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, WASM binario, binarios propietarios de tablas (ml_tables.bin, gbdt_forest.bin) |

## Arquitectura y entrenamiento

La suite se organiza en tres niveles. El nivel 1 (`ml/`) es un motor estadistico en Rust compilado a WebAssembly con tablas de 320 KB y un bosque LightGBM de 154 KB, con explicabilidad mediante TreeSHAP y latencias de 2,5 a 6,8 ms por articulo. El nivel 2 (`mmbert-small/`) es un verificador neuronal destilado de mmBERT-small con cabezas multiples (clasificacion de tres vias, prediccion de edicion y probabilidades por token), disponible en FP32, ONNX INT8 y un paquete Q4 para navegador. El nivel 3 (`mmbert-base/`) es el verificador maestro de 22 capas sobre mmBERT-base, en FP32 y ONNX INT8.

El entrenamiento emplea destilacion de conocimiento desde el modelo base hacia el small, y el autor indica que los conjuntos con licencia NC (`AIGC-text-bank`, `WildAI`) se excluyeron estrictamente de los gradientes de entrenamiento y se usaron solo para evaluacion fuera de distribucion. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Deteccion de texto generado por IA en ingles, chino y japones, con clasificacion de tres vias (humano, IA, IA editada).
- Deteccion de texto editado o pulido por IA (continuacion, reescritura, polish) segun los benchmarks AnxForever.
- Robustez frente a ataques adversariales y parafraseo fuera de distribucion (RAID + MAGE, 12 ataques).
- Evaluacion de sesgo contra autores no angloparlantes (ESL fairness sobre 183 articulos biomedicos).
- Inferencia en navegador mediante WebAssembly y WebGPU, sin dependencias en el nivel 1.
- Explicabilidad por frases y por token, con puntuacion AI por oracion y veredicto agregado.
- Soporte de despliegue en servidor mediante ONNX Runtime con cuantizacion INT8.
- No se documenta soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Moderacion de contenido en plataformas editoriales: el nivel 3 permite clasificar articulos completos de hasta 8.192 tokens con un AUROC de 0,9987 en el benchmark OOD-2026, adecuado para revision previa a publicacion.
- Verificacion en el navegador sin enviar datos al servidor: el nivel 1, de 679 KiB y 2,5-6,8 ms por articulo, permite integrar un aviso de "posible texto IA" en un editor web sin coste de infraestructura.
- Deteccion de trabajos academicos generados por IA: el benchmark de ESL fairness (0,00 por ciento de falsos positivos en el nivel 2 sobre 183 articulos de autores no angloparlantes) lo hace apto para revisiones con bajo riesgo de penalizar a autores legitimos.
- Analisis forense de documentos en chino: los benchmarks NLPCC-2025, C-ReD y AnxForever cubren DeepSeek-V3 y DeepSeek-R1 con TPR@1%FPR de hasta el 97,5 por ciento, util para auditoria de contenidos en medios chinos.
- Deteccion de reescritura y pulido en flujos de traduccion o copywriting: la cabeza de prediccion de edicion distingue texto original de texto retocado, lo que permite auditar pipelines de post-edicion automatica.
- Extension de navegador o plugin de correo: el paquete Q4 de 51,8 MB (45,1 MiB gzip) con WebGPU a unos 35 ms por articulo permite clasificar texto en cliente en portatiles convencionales.
- Investigacion en deteccion de IA: la disponibilidad de tres niveles con latencias y metricas publicas permite comparar un motor estadistico, un destilado y un maestro en el mismo corpus.

## Benchmarks y rendimiento

| Benchmark | Tarea y cobertura | ml/ (679 KB WASM) | mmbert-small/ (Q4 web) | mmbert-base/ (INT8) |
|---|---|---|---|---|
| OOD-2026 (N=700) | Zero-shot LLMs 2026 + humano pre-2022 (AUROC / TPR@1%FPR) | 0,9098 / 39,3 % | 0,9832 / 76,8 % | 0,9987 / 100,0 % |
| OOD-2026 claude-opus-5 | Recall@1%FPR / puntuacion media IA (n=12) | 0,0 % (19,6 %) | 41,7 % (95,1 %) | 100,0 % (95,7 %) |
| OOD-2026 ESL fairness | FPR en 183 papers biomedicos no angloparlantes (@1%FPR) | 1,09 % (2/183) | 0,00 % (0/183) | 0,55 % (1/183) |
| NLPCC-2025 ZH | DeepSeek-V3 zero-shot + ataques (AUROC / TPR@1%FPR) | 0,9647 / 58,3 % | 0,9840 / 75,5 % | 0,9922 / 90,3 % |
| C-ReD ZH | 5 generos x 9 LLMs (AUROC / TPR@1%FPR) | 0,9985 / 97,1 % | 0,9990 / 96,8 % | 0,9989 / 97,5 % |
| AnxForever ZH | Puro + continuacion/reescritura/pulido (AUROC / TPR@1%FPR / recall pulido) | 0,9800 / 79,8 % / 59,9 % | 0,9845 / 83,6 % / 72,7 % | 0,9847 / 75,5 % / 74,2 % |
| RAID + MAGE EN | 12 ataques adversariales + parafraseo OOD (AUROC / TPR@1%FPR) | 0,8272 / 44,5 % | 0,8975 / 53,9 % | 0,8621 / 50,7 % |
| Latencia por articulo | Apple M1 Max | 2,5-6,8 ms (WASM) | 214 ms CPU / ~35 ms WebGPU | 247 ms CPU |

## Requisitos de hardware

- Nivel 1: sin requisitos de GPU; 679 KiB de WASM y unos 2,7 MB con tablas, ejecutable en cualquier navegador o en Node.js.
- Nivel 2 en navegador: paquete Q4 de 51,8 MB; requiere WebGPU para los ~35 ms por articulo, o CPU para unos 214 ms.
- Nivel 2 en servidor: ONNX INT8 de 136 MB y FP32 de 538 MB; cabe en CPU y en GPU consumer con holgura (por ejemplo, RTX 4090 o superiores).
- Nivel 3 en servidor: ONNX INT8 de 295,9 MB y FP32 de 1,2 GB; apto para GPU consumer de 8 GB o mas, y para CPU con latencia de 247 ms por articulo en M1 Max.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider documentado), navegador con WebAssembly/WebGPU, Node.js, y carga directa con transformers para los safetensors.
- Throughput: no disponible; solo se documenta latencia por articulo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProseGuard | no disponible (mmBERT-small/base) | hasta 8.192 tokens | Deteccion IA multilingue con tres niveles y explicabilidad | MIT | Hugging Face + demo web |
| Modelos de deteccion de IA basados en RoBERTa (familia generica) | ~125 M | 512 tokens tipicamente | Clasificador binario humano/IA | variable | Hugging Face |
| Detectores comerciales (p. ej., APIs de deteccion) | no disponible | variable | Clasificacion propietaria en la nube | propietaria | API de pago |

No se dispone de datos publicos comparables de otros detectores en la informacion proporcionada; la comparativa se limita a categorias generales.

## Limitaciones y advertencias

- El rendimiento cae de forma notable en texto adversarial: en RAID + MAGE el mejor nivel alcanza 0,8975 de AUROC y 53,9 % de TPR@1%FPR, lejos de los resultados en texto no atacado.
- La deteccion de texto de modelos frontera muy recientes es desigual: en claude-opus-5 el nivel 1 obtiene 0 % de recall y el nivel 2 un 41,7 %, aunque el nivel 3 alcanza el 100 % sobre solo 12 muestras.
- Riesgo de falsos positivos en autores no nativos: incluso el mejor nivel registra un 0,55 % de FPR en el conjunto ESL, y el nivel 1 sube al 1,09 %.
- La cobertura linguistica se limita a ingles, chino y japones; el resto de idiomas no esta validado.
- El repositorio mezcla tres niveles y requiere descarga selectiva; descargar todo supone 2,4 GB.
- No se documentan sesgos demograficos mas alla del analisis ESL, ni el volumen o composicion del corpus de entrenamiento.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.
- El uso como prueba definitiva de autoria es desaconsejable: las metricas son probabilisticas y dependen del modelo generador y del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElderRyan/proseguard
- Demo en navegador: https://aidetect.rist.edu.rs
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Referencia del paper de mmBERT: Marone et al., 2025 (arXiv:2509.06888)
