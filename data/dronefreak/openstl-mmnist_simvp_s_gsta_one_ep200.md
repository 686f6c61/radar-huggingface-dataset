# dronefreak/OpenSTL-mmnist_simvp_s_gsta_one_ep200

## Resumen

OpenSTL-mmnist_simvp_s_gsta_one_ep200 es un checkpoint de investigacion para prediccion espacio-temporal de video, concretamente para la tarea de pronostico de fotogramas futuros sobre el conjunto de datos Moving MNIST (10 fotogramas de entrada, 10 de salida, 64x64 pixeles, un canal). No es un modelo de lenguaje: es una red convolucional recurrente de tipo SimVP (Simplified Video Prediction) en su variante "small" aumentada con el modulo de atencion espacio-temporal gSTA. Lo publica el usuario dronefreak como espejo no oficial de los pesos originales del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University.

El modelo resuelve un problema acotado: dado un video corto de digitos MNIST moviendose por un lienzo, predecir los siguientes fotogramas de forma plausible y metricamente fiel. Es relevante como referencia reproducible de benchmark y como pieza de investigacion en prediccion de video, no como modelo de produccion general.

Con 46,77 millones de parametros, 16,5 GFLOPs por inferencia y 282 FPS reportados, es un modelo ligero que corre en CPU y en GPUs de consumo. Su licencia Apache-2.0 facilita su reutilizacion, aunque el alcance practico queda limitado al dominio sintetico de Moving MNIST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional con modulo de translacion) + gSTA (atencion espacio-temporal) |
| Parametros totales | 46.786.561 (46,77 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada (10 x 1 x 64 x 64) y 10 de salida |
| Tipos de cuantizacion | no disponible (checkpoint en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) y PyTorch .pth (mmnist_simvp_s_gsta_one_ep200.pth) |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde de modulos recurrentes complejos y de mecanismos de atencion costosos en su forma original: un encoder convolucional comprime cada fotograma, un modulo de traduccion modela la evolucion temporal en el espacio latente y un decoder reconstruye los fotogramas futuros. La variante gSTA incorpora un bloque de atencion espacio-temporal global que mejora la captura de dependencias de largo alcance entre parches y fotogramas. El checkpoint corresponde a la configuracion "small" (S) del benchmark OpenSTL.

El entrenamiento se realizo durante 200 epocas con planificador OneCycle sobre Moving MNIST, un conjunto sintetico generado a partir de digitos MNIST (Srivastava et al., ICML 2015) en el que dos digitos se desplazan y rebotan dentro de un lienzo de 64x64. No se documenta en la informacion disponible el numero exacto de tokens ni de muestras, ni el uso de RLHF o DPO (no aplicables a este tipo de modelo). El checkpoint es un espejo bit a bit del peso original publicado en el release `mmnist-weights` de OpenSTL; el autor verifica carga estricta y forward en CPU con OpenSTL v0.3.0, pero no ha reevaluado las metricas.

## Capacidades

- Prediccion de fotogramas futuros en video: genera 10 fotogramas a partir de 10 observados, con resolucion 64x64 y un canal.
- Modelado de movimiento y trayectorias: aprende dinamicas de traslacion y rebote de objetos simples en escenas sinteticas.
- Inferencia determinista y rapida: 282 FPS reportados, adecuada para experimentacion a gran escala.
- Ejecucion en CPU: el forward funciona sin GPU, segun la verificacion del autor.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision general, audio ni modo de razonamiento.
- No es un modelo generativo de texto: no produce lenguaje natural.

## Casos de uso

- Reproduccion de benchmarks de prediccion de video: sirve para validar implementaciones de SimVP + gSTA contra las metricas publicadas (MSE 26,69; SSIM 0,9402) en un entorno controlado.
- Docencia e investigacion en vision por computador: ejemplo minimo y ligero para estudiar prediccion espacio-temporal sin necesidad de grandes recursos.
- Pruebas de infraestructura de despliegue: al correr en CPU y ocupar 0,4 GB, permite validar pipelines de carga de safetensors y de inferencia por lotes.
- Generacion de datos sinteticos de video: puede emplearse para aumentar o contrastar secuencias de Moving MNIST en experimentos de augmentation.
- Baseline en estudios comparativos: punto de referencia para medir mejoras de arquitecturas mas recientes sobre el mismo conjunto.
- Prototipado de sistemas de alerta temprana en escenarios simplificados: permite ensayar el bucle observacion-prediccion antes de escalar a datos reales.
- Integracion en cuadernos de experimentacion: su bajo coste computacional facilita barridos de hiperparametros y comparaciones rapidas.

## Benchmarks y rendimiento

Los datos proceden de la documentacion de OpenSTL y no han sido re-medidos por el autor del espejo.

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 46,8 M | 16,5 G | 282 | 26,69 | 77,19 | 0,9402 | 38,35 / 22,78 (dos valores reportados) |

Nota: la model card muestra dos valores de PSNR (38,35 y 22,78) para la misma fila, sin aclarar la discrepancia; debe tratarse como dato no consolidado.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para un lote de 1 (46,77 M de parametros, unos 187 MB de pesos, mas activaciones de 10 x 1 x 64 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y en CPU: el autor verifica el forward en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y timm <= 0.6.11; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 282 FPS reportados en la configuracion de referencia; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + gSTA (este) | 46,77 M | 10 -> 10 fotogramas, 64x64 | Prediccion de video en Moving MNIST | Apache-2.0 | Hugging Face (espejo no oficial) |
| SimVP (variante base, sin gSTA) | no disponible en la informacion | 10 -> 10 fotogramas | Prediccion de video | Apache-2.0 | OpenSTL |
| Otras variantes OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | 10 -> 10 fotogramas | Prediccion de video | Apache-2.0 | OpenSTL |

No se dispone de datos comparativos detallados de rendimiento entre variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo se ha entrenado y evaluado en Moving MNIST sintetico; no generaliza a video real ni a otros conjuntos sin reentrenamiento.
- Resolucion y canales fijos: 64x64 y un solo canal; no admite entradas de mayor resolucion ni color sin cambios en la arquitectura.
- Ventana fija: exactamente 10 fotogramas de entrada y 10 de salida; no hay contexto variable.
- Riesgo de alucinacion visual: las predicciones pueden ser plausibles pero incorrectas en trayectorias complejas o solapamientos.
- No es un modelo de lenguaje: no debe evaluarse con criterios de NLP ni usarse para tareas textuales.
- Espejo no oficial: el autor no esta afiliado a OpenSTL; las metricas no han sido re-medidas y la model card contiene un PSNR ambiguo.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (MNIST y Moving MNIST) tienen sus propias condiciones, que pueden restringir ciertos usos.
- Sin garantias de produccion: no hay documentacion sobre robustez, sesgos ni comportamiento fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_gsta_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
