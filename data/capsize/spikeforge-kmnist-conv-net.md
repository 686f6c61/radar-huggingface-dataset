# capsize/spikeforge-kmnist-conv-net

## Resumen

`capsize/spikeforge-kmnist-conv-net` es un checkpoint de red neuronal de impulsos (SNN, spiking neural network) de tipo convolucional, entrenado y verificado por el proyecto SpikeForge. Resuelve una tarea acotada de clasificacion de imagenes sobre el conjunto de datos Kuzushiji-MNIST (KMNIST), que contiene caracteres cursivos japoneses en escala de grises de 28x28 pixeles.

El modelo se distribuye como un archivo de pesos PyTorch de 46 765 bytes (unos 46 KB), lo que lo convierte en un artefacto muy ligero orientado a experimentacion con computacion neuromorfica y a la reproduccion de referencias, no a produccion a gran escala. Su relevancia radica en que sirve como punto de partida reproducible para pipelines SNN con `snntorch` y exportacion al formato NIR (Neuromorphic Intermediate Representation), util en investigacion sobre hardware neuromorfico.

No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto ni soporte multilingue. Es un clasificador de imagenes de 10 clases entrenado durante 5 epocas con 25 pasos temporales y semilla 0 sobre CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos convolucional (LIF convolucional con funcion de reemplazo ATan, framework `snntorch`) |
| Parametros totales | No disponible (el archivo de pesos ocupa 46 765 bytes; el numero de parametros no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (clasificador de imagenes, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause (pesos); datos de entrenamiento bajo CC-BY-SA-4.0 |
| Formato de pesos | PyTorch (`.pt`), archivo `kmnist-conv-net.pt`, SHA-256 `3fe9c3e3706f3413f148bbba74655172b092a3e03a96622230678095df8f93dc` |

## Arquitectura y entrenamiento

La topologia declarada es `conv_net`, implementada con `snntorch` como capas LIF (Leaky Integrate-and-Fire) convolucionales y funcion de reemplazo de gradiente ATan. El modelo opera en modo de tiempo discreto con 25 pasos temporales por inferencia, lo que es habitual en SNN para acumular potenciales de membrana antes de emitir la decision de clase.

El entrenamiento se realizo sobre la particion completa de entrenamiento de KMNIST durante 5 epocas, con semilla 0 y en GPU CUDA. El autor indica explicitamente que se trata de una configuracion de referencia con hiperparametros estandar y no de un intento ajustado de alcanzar el estado del arte. La reproduccion se documenta mediante el comando `python scripts/train_reference_models.py --only kmnist-conv-net`. El modelo se etiqueta con NIR (Neuromorphic Intermediate Representation), lo que sugiere compatibilidad con flujos de exportacion hacia simuladores y plataformas neuromorficas.

## Capacidades

- Clasificacion de imagenes en 10 clases sobre KMNIST (caracteres cursivos japoneses de 28x28 en escala de grises).
- Inferencia en modo de impulsos con 25 pasos temporales, adecuada para simulacion neuromorfica.
- Exportacion a NIR para interoperabilidad con herramientas de hardware neuromorfico.
- Integracion con el ecosistema SpikeForge (`spikeforge`, `spikeforge-hub`) y con `snntorch`/PyTorch.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reproduccion de referencias en investigacion SNN: el checkpoint permite verificar resultados de entrenamiento con hiperparametros estandar y comparar variantes de topologia o funcion de reemplazo sin reentrenar desde cero.
- Validacion de pipelines de exportacion NIR: sirve como modelo de prueba ligero para comprobar que la conversion de pesos PyTorch a NIR produce artefactos correctos antes de desplegar en simuladores neuromorficos.
- Docencia y formacion en redes de impulsos: su tamano de 46 KB y su tarea acotada lo hacen adecuado para laboratorios practicos sobre codificacion temporal, LIF y aprendizaje con gradientes sustitutos.
- Pruebas de integracion del ecosistema SpikeForge: el comando `spikeforge-hub inspect reference/kmnist-conv-net` permite validar la instalacion de `spikeforge` y `spikeforge-hub` en entornos nuevos.
- Clasificacion de caracteres cursivos japoneses en prototipos: puede emplearse como componente de demostracion en aplicaciones de reconocimiento de escritura historica, siempre que se acepte su precision del 86,43 %.
- Benchmark interno de eficiencia energetica: al ser una SNN con 25 pasos temporales, puede usarse como linea base para medir consumo y latencia en simuladores o hardware neuromorfico frente a redes densas equivalentes.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Muestras | Verificado |
|---|---|---|---|---|---|
| Clasificacion de imagenes | KMNIST | Accuracy | 86,43 % | 10 000 (held-out) | No |

Los datos proceden del `model-index` declarado por el autor. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minimo (el archivo de pesos ocupa 46 765 bytes; el modelo cabe holgadamente en cualquier GPU consumer).
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: `spikeforge` / `spikeforge-hub` (flujo oficial), `snntorch` sobre PyTorch, y exportacion a NIR para simuladores neuromorficos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El checkpoint es una referencia interna de SpikeForge y no se han publicado comparativas con otras SNN sobre KMNIST.

## Limitaciones y advertencias

- Tarea muy acotada: solo clasifica imagenes KMNIST de 28x28 en 10 clases; no es un modelo de proposito general.
- Precision moderada: 86,43 % en held-out, resultado de una configuracion de referencia con 5 epocas y sin ajuste fino; el autor lo declara explicitamente como no orientado al estado del arte.
- Resultado no verificado: el `model-index` marca la metrica como `verified: false`.
- Sin datos de sesgo: no se han publicado analisis de sesgos ni de robustez frente a perturbaciones.
- Licencia de pesos BSD-3-Clause, permisiva para uso comercial; los datos de entrenamiento (KMNIST) estan bajo CC-BY-SA-4.0, por lo que deben respetarse las obligaciones de atribucion y comparticion derivadas del dataset.
- Dependencia de `snntorch` y del ecosistema SpikeForge: la inferencia requiere instalar esas librerias; no hay formatos alternativos (GGUF, ONNX, safetensors) declarados.
- Sin soporte de idiomas, contexto ni generacion de texto: no debe evaluarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/capsize/spikeforge-kmnist-conv-net
- SpikeForge (web): https://spikeforge.net/
- SpikeForge (model hub): https://spikeforge.net/hub/
- SpikeForge (GitHub): https://github.com/Capsize-Games/spikeforge
- Dataset KMNIST (CODH): doi:10.20676/00000341
