# capsize/spikeforge-fashion-fc-legacy

## Resumen

`capsize/spikeforge-fashion-fc-legacy` es un checkpoint de red neuronal de impulsos (SNN, *spiking neural network*) de tipo fully-connected, entrenado sobre Fashion-MNIST y publicado por el proyecto SpikeForge (Capsize Games) como modelo de referencia dentro de su hub. No es un modelo de lenguaje: es un clasificador de imagenes de 10 clases (camisetas, pantalones, zapatos, etc.) que opera con 25 pasos temporales y produce una precision del 75,55 % sobre las 10 000 muestras de test oficiales.

Su relevancia es acotada pero clara: sirve como linea base reproducible y verificable para flujos neuromorficos en PyTorch/snntorch, con pesos de tan solo 414 387 bytes y entrenamiento en CPU (3 epocas, semilla 0). El autor lo describe explicitamente como una configuracion de referencia con hiperparametros estandar, no como un intento de alcanzar el estado del arte. Resulta util para validar pipelines de conversion a NIR, comparar topologias SNN y como punto de partida en investigacion sobre computacion neuromorfica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (SNN) fully-connected, topologia `fc_legacy` |
| Parametros totales | no disponible (tamano del fichero de pesos: 414 387 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes; 25 pasos temporales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | BSD-3-Clause (pesos); datos de entrenamiento MIT |
| Formato de pesos | `.pt` (PyTorch), fichero `fashion-fc-legacy.pt` |
| Framework | snntorch (libreria `spikeforge`) |
| Dataset | zalando-datasets/fashion_mnist |
| Tarea | image-classification (10 clases) |
| SHA-256 de pesos | `0b35855b09e899845753b666a1d082cde66e3bf8e720f258c934292d680255b1` |

## Arquitectura y entrenamiento

El modelo es una red neuronal de impulsos de capas completamente conectadas (`fc_legacy`) implementada con snntorch y empaquetada mediante la libreria SpikeForge. La inferencia se ejecuta en 25 pasos temporales, lo que implica un regimen de codificacion temporal de la entrada y acumulacion de potenciales de membrana a lo largo de esos pasos. El numero exacto de capas y neuronas por capa no esta detallado en la model card.

El entrenamiento se realizo sobre el split completo de entrenamiento de Fashion-MNIST durante 3 epocas, con semilla 0 y en CPU. No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un clasificador. La reproducibilidad esta explicitamente documentada mediante el comando `python scripts/train_reference_models.py --only fashion-fc-legacy`. El autor indica que se trata de una configuracion de referencia con hiperparametros estandar y no de un modelo optimizado para maximizar precision.

## Capacidades

- Clasificacion de imagenes en 10 categorias de Fashion-MNIST (camiseta, pantalon, jersey, vestido, abrigo, sandalia, camisa, zapatilla, bolso, botin).
- Procesamiento con codificacion temporal en 25 pasos (SNN, no ANN convencional).
- Inferencia en CPU viable dado el reducido tamano del checkpoint (menos de 0,5 MB).
- Compatibilidad con el ecosistema SpikeForge Hub para inspeccion y despliegue (`spikeforge-hub inspect`).
- Exportacion potencial a NIR (Neural Intermediate Representation) por las etiquetas del repositorio, aunque no se documenta el procedimiento.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Linea base reproducible en investigacion SNN: permite comparar nuevas topologias o tecnicas de entrenamiento contra un resultado verificado (75,55 % en 10 000 muestras) con semilla y comando de reproduccion conocidos.
- Validacion de pipelines de conversion a NIR: al estar etiquetado con `nir`, sirve para probar herramientas de exportacion hacia frameworks neuromorficos o simuladores de hardware.
- Docencia y formacion en computacion neuromorfica: el modelo es lo bastante pequeno para entrenarse en CPU en minutos, lo que facilita demostraciones en aula sin GPU.
- Pruebas de integracion del hub SpikeForge: util para verificar que el flujo `pip install spikeforge spikeforge-hub` y `inspect` funciona correctamente antes de desplegar modelos mayores.
- Clasificacion de prendas en prototipos de bajo consumo: en escenarios donde el coste energetico importa y la precision del 75,55 % es aceptable, un SNN de este tamano puede ejecutarse en microcontroladores o hardware neuromorfico.
- Benchmarking de latencia en CPU: al ser un modelo diminuto, permite medir overhead del runtime snntorch y de la codificacion temporal sin que el coste computacional del modelo lo enmascare.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor | Muestras | Verificado |
|---|---|---|---|---|---|
| Image classification | zalando-datasets/fashion_mnist | Accuracy | 75,55 % | 10 000 (held-out) | No |

No se han publicado otros resultados de benchmarks en la informacion disponible. Como referencia contextual, el autor senala que se trata de una configuracion de referencia con hiperparametros estandar, no de un intento de alcanzar el estado del arte en Fashion-MNIST.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (414 387 bytes); el consumo real dependera del runtime y del tamano de lote, pero es despreciable.
- GPU recomendadas: no se requiere GPU; el autor entreno en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) ejecutaria la inferencia sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer, e incluso en CPU y en hardware embebido.
- Opciones de despliegue: snntorch/PyTorch con la libreria `spikeforge` y `spikeforge-hub`; exportacion a NIR potencialmente para simuladores neuromorficos (no documentada en detalle). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia generica de la categoria, los clasificadores SNN sobre Fashion-MNIST suelen reportar precisiones en el rango 70-90 % segun topologia y numero de pasos temporales, pero no se incluyen cifras verificadas de alternativas concretas en esta ficha.

| Modelo | Parametros | Contexto / pasos | Accuracy Fashion-MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| capsize/spikeforge-fashion-fc-legacy | no disponible (414 KB de pesos) | 25 pasos temporales | 75,55 % | BSD-3-Clause | Hugging Face / SpikeForge Hub |
| Alternativas SNN comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precision moderada: 75,55 % en Fashion-MNIST queda por debajo de lo que alcanzan redes convolucionales clasicas (habitualmente por encima del 90 %), coherente con ser una configuracion de referencia sin ajuste.
- Entrenamiento minimo: solo 3 epocas y semilla unica (0); no hay estudio de varianza entre semillas ni intervalos de confianza.
- Ambito muy restringido: solo clasifica las 10 clases de Fashion-MNIST; no generaliza a otras tareas ni a imagenes fuera de esa distribucion.
- Sin soporte linguistico ni de generacion: no es un modelo de lenguaje, por lo que no aplican capacidades de texto, codigo o agentes.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de clasificacion erronea en clases visualmente proximas (p. ej. camiseta frente a jersey).
- Resultado no verificado: el propio model-index marca `verified: false`; la cifra procede del autor.
- Licencia BSD-3-Clause en los pesos y MIT en los datos: permisivas para uso comercial, pero conviene conservar las atribuciones exigidas por ambas licencias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, con soporte comunitario limitado.
- Documentacion escasa: no se detalla el numero de capas, neuronas por capa ni el esquema de codificacion de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/capsize/spikeforge-fashion-fc-legacy
- Sitio del proyecto SpikeForge: https://spikeforge.net/
- Hub de SpikeForge: https://spikeforge.net/hub/
- Repositorio GitHub de SpikeForge: https://github.com/Capsize-Games/spikeforge
- Dataset Fashion-MNIST: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
- Atribucion del dataset (Zalando SE): https://tech.zalando.com
