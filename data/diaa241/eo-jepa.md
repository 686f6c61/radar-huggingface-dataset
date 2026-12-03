# Diaa241/EO-JEPA

## Resumen

EO-JEPA es un modelo de mundo latente (world model) para la predicción de la dinámica de la superficie terrestre a partir de imágenes de satélite Sentinel-2. Lo desarrollan Diaa Addeen Abuhani, Mohamed Atef Abouelhadid, Muhammad Akhtar Munir, Hiyam Debary, Fahad Shahbaz Khan y Salman Khan, vinculados al grupo MBZUAI-ORYX. El modelo aborda un problema concreto de la teledetección: pronosticar la evolución de la vegetación y la reflectancia del suelo a horizontes de meses o incluso anos, no solo en el siguiente fotograma.

Tecnicamente es un modelo de mundo condicionado por acciones. El estado de la superficie terrestre se representa como un estado latente, el clima diario de ERA5-Land actua como la accion que lo impulsa, y un predictor de atencion causal por bloques avanza el estado integramente en el espacio latente. Los pixeles solo se decodifican en la salida, de modo que el rollout no reconstruye imagenes intermedias. El predictor tiene 25 millones de parametros, se inicializa desde V-JEPA 2 y se apoya en un encoder semantico DOFA ViT-B/16 congelado y en un VAE especifico (EO-VAE) para la decodificacion a reflectancia (R, G, B, NIR).

Su relevancia actual radica en que mejora de forma medible el estado del arte en los benchmarks de referencia (EarthNet2021 y EO-WM): +4,4 puntos de EarthNetScore en la pista estacional de 700 dias y el doble de correlacion en la prediccion del cambio interanual. Es, ademas, un modelo pequeno y ligero (repo de 0,9 GB) con licencia MIT, lo que facilita su reproduccion y su uso en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor transformer de mundo latente accion-condicionado (V-JEPA 2-AC), 12 bloques, anchura 384, atencion causal por bloques con 3D RoPE; encoder semantico DOFA ViT-B/16 congelado y EO-VAE para decodificacion |
| Parametros totales | 25 M en el predictor; componentes auxiliares (DOFA ViT-B/16, EO-VAE) descargados aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Rollout por fragmentos de 100 dias; horizonte evaluado de hasta 700 dias |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de teledeteccion, no linguistico) |
| Licencia | MIT para el predictor y el codigo; ficheros EO-VAE bajo Apache-2.0; DOFA (CC-BY-4.0) no se redistribuye |
| Formato de pesos | `.pt` (diccionarios de tensores PyTorch, cargables con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

EO-JEPA combina tres piezas. En primer lugar, un encoder semantico congelado (DOFA ViT-B/16, bloques 4/8/12) que produce tokens semanticos de 2304 dimensiones por parche. En segundo lugar, un encoder EO-VAE congelado que genera tokens decodificables de 2 x 128 dimensiones por parche. En tercer lugar, el predictor entrenado: 12 bloques de anchura 384 con atencion causal por bloques y 3D RoPE, junto con un encoder meteorologico que transforma 15 variables de ERA5-Land en 90 dias antecedentes en un token de accion por cada paso de 10 dias.

Cada paso de 10 dias consume dos fotogramas Sentinel-2 de 128 x 128 px a 20 m, mascara de nubes, modelo digital de elevacion, fecha y el embedding Tessera del ano anterior como contexto de la superficie terrestre. El predictor avanza el estado latente sin reconstruir pixeles; solo el decodificador EO-VAE final convierte el estado en reflectancia. Para horizontes largos se emplea un rollout por fragmentos de 100 dias. El checkpoint publicado corresponde a la semilla 0, inicializado desde V-JEPA 2, con el decodificador alineado a las predicciones del predictor sobre los cubos de entrenamiento de EarthNet2021.

## Capacidades

- Prediccion de la evolucion de la superficie terrestre a horizontes de meses a anos (hasta 700 dias evaluados).
- Pronostico de reflectancia en las bandas R, G, B y NIR a 20 m de resolucion.
- Modelado de la respuesta de la vegetacion a variables meteorologicas (15 variables ERA5-Land).
- Rollout latente por fragmentos de 100 dias para horizontes largos.
- Condicionamiento por accion: el clima observado del periodo de pronostico impulsa la trayectoria del estado latente.
- Uso de contexto interanual (embedding Tessera del ano anterior).
- No soporta tool calling, function calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Monitorizacion de sequias y estres hidrico: el modelo permite simular como evoluciona la vegetacion bajo una serie de condiciones meteorologicas observadas, util para detectar perdidas de vigor antes de que sean visibles en la siguiente adquisicion.
- Evaluacion de impacto climatico sobre cultivos: con horizontes de 700 dias se pueden proyectar cambios estacionales en la reflectancia y la cobertura vegetal para analisis agronomicos.
- Validacion de modelos climaticos y de superficie: al medir como la superficie sigue un clima conocido, sirve como referencia para comparar simulaciones de modelos fisicos.
- Investigacion en teledeteccion: reproduccion de los benchmarks EarthNet2021 y EO-WM para comparar nuevas arquitecturas de world models.
- Planificacion de observacion satelital: la capacidad de pronosticar en el espacio latente permite estimar la evolucion esperada entre pasadas y priorizar adquisiciones.
- Seguimiento de cambios interanuales: la metrica PDC del modelo (correlacion entre cambio predicho y observado ano a ano) lo hace adecuado para estudios de tendencias de largo plazo en Europa a 20 m.
- Educacion y prototipado: su tamano reducido (predictor de 25 M) y su licencia MIT facilitan experimentos en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Metrica | EO-JEPA |
|---|---|---|
| EarthNet2021 IID (100 d) | ENS | 0,329 |
| EarthNet2021 OOD (100 d) | ENS | 0,320 |
| EarthNet2021 Extreme (200 d) | ENS | 0,282 |
| EarthNet2021 Seasonal (700 d) | ENS | 0,263 |
| EO-WM Extreme Summer | ENS | 0,271 |
| EO-WM Seasonal pairs | ENS / DHR / PDC | 0,317 / 0,760 / 0,587 |

Comparativas declaradas por el autor: +4,4 puntos ENS sobre el mejor modelo aprendido en la pista Seasonal (0,263 frente a 0,219), +0,8 en Extreme (0,282 frente a 0,274), +1,7 en Extreme Summer (0,271 frente a 0,254) y el doble de correlacion PDC en EO-WM (0,587 frente a 0,294).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el predictor ocupa 100 MB y el EO-VAE 382 MB, por lo que el modelo completo es muy ligero y cabe en GPUs de consumo.
- GPU recomendadas: cualquier GPU con CUDA; el ejemplo de la model card carga el modelo en `cuda`. No se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: si, dado el tamano de los pesos (menos de 0,5 GB en total para predictor y VAE), aunque se requiere ademas DOFA ViT-B/16 y EO-VAE base descargados aparte.
- Opciones de despliegue: PyTorch nativo mediante `WorldModel.load(...)`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento (ENS Seasonal 700 d) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EO-JEPA | 25 M (predictor) | Rollout de 700 d por fragmentos de 100 d | 0,263 | MIT (predictor) | Hugging Face y GitHub |
| Mejor modelo aprendido previo (segun el autor) | No disponible | No disponible | 0,219 | No disponible | No disponible |
| V-JEPA 2 (base arquitectonica) | No disponible | No disponible | No aplica (otro dominio) | MIT | No disponible en esta ficha |

No se dispone de datos detallados de otros modelos comparables de prediccion de superficie terrestre en la informacion proporcionada.

## Limitaciones y advertencias

- Los pronosticos se impulsan con el clima ERA5-Land observado del periodo de pronostico, siguiendo el protocolo EarthNet; por tanto miden como sigue la superficie a un clima conocido, no la habilidad de pronostico operativo.
- El modelo es determinista y subestima las caidas de vegetacion mas pronunciadas.
- El entrenamiento y la evaluacion cubren Europa a 20 m de resolucion; la transferencia a otras regiones no esta probada.
- No se documentan sesgos especificos, pero al ser un modelo regional su comportamiento fuera de la distribucion de entrenamiento es incierto.
- Riesgo de alucinacion en el sentido de generar estados latentes plausibles no respaldados por la observacion, especialmente en horizontes largos.
- Restricciones de licencia: el predictor y el codigo son MIT; los ficheros EO-VAE se distribuyen bajo Apache-2.0; DOFA (CC-BY-4.0) no se redistribuye y debe descargarse de su fuente original.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/Diaa241/EO-JEPA
- Paper (arXiv): https://arxiv.org/abs/2611.41220
- Pagina del proyecto: https://mbzuai-oryx.github.io/EO-JEPA/
- Codigo: https://github.com/mbzuai-oryx/EO-JEPA
- Pesos DOFA: https://huggingface.co/earthflow/DOFA
- Pesos EO-VAE base: https://huggingface.co/nilsleh/eo-vae
