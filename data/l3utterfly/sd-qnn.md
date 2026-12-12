# l3utterfly/sd-qnn

## Resumen

sd-qnn es un repositorio de modelos de difusion (Stable Diffusion) empaquetados por l3utterfly para su uso con Layla v5, una red de inferencia distribuida orientada a ejecucion local de modelos de IA. El repositorio no contiene un modelo de lenguaje ni una arquitectura transformer nueva, sino una coleccion de pesos de Stable Diffusion convertidos y optimizados para el runtime QNN de Qualcomm, lo que permite ejecutar generacion de imagenes sobre aceleradores hardware de Qualcomm (SoCs Snapdragon con NPU Hexagon).

El problema que resuelve es el despliegue eficiente de difusion en dispositivos moviles y edge: al apoyarse en el Qualcomm AI Engine Direct (QNN), los pesos se adaptan a las unidades de procesamiento neuronal integradas en los chips, reduciendo el consumo energetico y la latencia frente a una ejecucion puramente en CPU o GPU generica. Layla v5 actua como capa de orquestacion que consume estos modelos empaquetados.

La relevancia actual viene del interes creciente por inferencia de difusion en local y en movil, sin depender de la nube. El repo ocupa 115 GB, lo que sugiere que incluye multiples variantes y precisiones de pesos (no un unico checkpoint). La licencia declarada es Apache 2.0. No hay informacion publica sobre parametros, contexto ni benchmarks en la model card, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (familia Stable Diffusion), empaquetada para Qualcomm QNN |
| Parametros totales | no disponible (depende de la variante incluida) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion de salida no especificada) |
| Tipos de cuantizacion | no disponible (orientado a precisiones soportadas por QNN) |
| Idiomas soportados | no disponible (prompts en texto; idioma no declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (empaquetado para runtime QNN de Qualcomm; no safetensors/GGUF estandar) |

## Arquitectura y entrenamiento

El repositorio agrupa modelos de difusion latente de la familia Stable Diffusion. En este tipo de arquitectura, un autoencoder comprime la imagen a un espacio latente, un UNet denoisa iterativamente en ese espacio y un codificador de texto (tipicamente CLIP) condiciona la generacion a partir del prompt. l3utterfly no entrena un modelo nuevo: empaqueta y convierte pesos existentes para que funcionen bajo Layla v5 con el backend QNN de Qualcomm.

La innovacion tecnica no esta en el entrenamiento sino en el empaquetado y la compilacion para hardware: el uso de Qualcomm AI Engine Direct (QNN) permite mapear las operaciones del UNet y del VAE a la NPU Hexagon de los SoC Snapdragon. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo ajuste fino o RLHF, porque el autor no lo documenta y el modelo subyacente es de terceros (Stability AI y afines). Tampoco se detalla que variantes concretas de Stable Diffusion estan incluidas ni cuantas.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) mediante difusion latente.
- Ejecucion sobre aceleradores Qualcomm via QNN, pensada para dispositivos edge y moviles.
- Integracion con Layla v5 como runtime de orquestacion.
- Posible soporte de variantes de Stable Diffusion con distintas caracteristicas (no detalladas en la model card).
- No se documenta soporte de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.
- Capacidades multilingues de prompt: no disponibles.

## Casos de uso

- Generacion de imagenes en dispositivo movil: desplegar el modelo empaquetado para QNN en un telefono con SoC Snapdragon permite crear imagenes sin enviar el prompt a la nube, lo que reduce latencia y mejora la privacidad.
- Aplicaciones de creatividad offline: apps de diseno o edicion que necesitan generar variaciones de imagen sin conexion, aprovechando la NPU para no agotar la bateria.
- Prototipado en edge con Layla v5: desarrolladores que ya usan la red de Layla pueden incorporar generacion de imagenes como capacidad adicional dentro de su pipeline local.
- Investigacion en inferencia eficiente: comparar el rendimiento de difusion sobre NPU Qualcomm frente a CPU/GPU generica usando estos pesos como referencia.
- Demos y pruebas de concepto de IA generativa local: escenarios donde se quiere mostrar generacion de imagenes en hardware de bajo consumo sin infraestructura cloud.
- Evaluacion de empaquetado QNN: servir como base para estudiar como se compilan y cuantizan las operaciones de un UNet de difusion para un acelerador concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no disponible. Al estar orientado a QNN, el requisito principal es un SoC Qualcomm compatible, no una GPU dedicada.
- GPU recomendadas: no aplica en el flujo previsto; el backend objetivo es la NPU Hexagon de Qualcomm. Para ejecucion fuera de QNN haria falta reconvertir los pesos a un formato estandar (no incluido).
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el empaquetado no esta pensado para CUDA.
- Opciones de despliegue: Layla v5 con backend Qualcomm QNN. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no de difusion en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Enfoque |
|---|---|---|---|---|---|
| l3utterfly/sd-qnn | Difusion empaquetada para QNN | no disponible | no disponible | Apache 2.0 | Edge/movil Qualcomm |
| Stable Diffusion (original) | Difusion latente | ~0,86B (UNet) | 512x512 tipico | CreativeML OpenRAIL-M | GPU generica |
| SDXL | Difusion latente | ~2,6B (UNet) | 1024x1024 | CreativeML OpenRAIL++-M | GPU de alta gama |

La comparativa es orientativa: sd-qnn no aporta un modelo nuevo sino un empaquetado; sus diferencias frente a Stable Diffusion o SDXL estan en el runtime objetivo (QNN) y no en capacidades de generacion. Los datos de parametros de las alternativas corresponden a los UNet publicos y pueden variar segun la variante.

## Limitaciones y advertencias

- La model card es practicamente vacia: no hay informacion sobre variantes incluidas, resolucion, pasos de muestreo ni metricas.
- Al ser un empaquetado para QNN, su utilidad queda restringida a hardware Qualcomm compatible; no es portable a CUDA sin reconversion.
- Riesgo de sesgos y alucinaciones visuales heredado de los modelos Stable Diffusion subyacentes (estereotipos en la generacion, artefactos en manos y texto).
- Posibles restricciones adicionales derivadas de las licencias de los modelos originales de difusion, aunque el repo declare Apache 2.0; conviene verificar la procedencia de cada variante antes de uso comercial.
- Sin garantias de mantenimiento: el repo tiene 0 descargas y la fecha de actualizacion es futura respecto a la creacion, lo que sugiere metadatos poco fiables.
- No apto para tareas de lenguaje, razonamiento o codigo: es un modelo de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/l3utterfly/sd-qnn
- Layla Network: https://www.layla-network.ai/
- Documentacion de Qualcomm AI Engine Direct (QNN): https://docs.qualcomm.com/bundle/publicresource/topics/80-63442-50/introduction.html
