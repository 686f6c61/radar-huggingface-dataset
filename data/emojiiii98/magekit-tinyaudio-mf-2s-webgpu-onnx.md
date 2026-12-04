# emojiiii98/magekit-tinyaudio-mf-2s-webgpu-onnx

## Resumen

TinyAudio-MF 2-second WebGPU ONNX es una exportación del modelo TinyAudio-MF, desarrollado originalmente por junxiliu, orientada a la generación de efectos de sonido de dos segundos de duración a partir de descripciones textuales. Esta versión concreta, publicada por el usuario emojiiii98, empaqueta los grafos en formato ONNX y los adapta para su ejecución en navegador mediante ONNX Runtime Web con aceleración WebGPU, con respaldo en WASM para compatibilidad. El problema que resuelve es llevar un modelo de texto-a-audio de pequeño tamaño al entorno del cliente sin depender de servidores.

El modelo se basa en la arquitectura TinyAudio, que combina un codificador de texto ModernBERT, un paso de generación MeanFlow y un decodificador VAE. La exportación utiliza un único paso MeanFlow con 87 frames latentes, y el decodificador produce 88.200 muestras mono a 44,1 kHz, es decir, exactamente dos segundos de audio. El tamaño total del repositorio es de aproximadamente 0,1 GB, con una descarga combinada de modelo y tokenizador de unos 128 MB.

La relevancia de esta ficha radica en su enfoque práctico: es un ejemplo de despliegue de modelos generativos de audio en el navegador con cuantización mixta INT8/FP16 y sin necesidad de infraestructura de servidor. Está pensado para flujos de trabajo como MageKit, que generan efectos de sonido directamente en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyAudio (codificador de texto ModernBERT + paso MeanFlow + decodificador VAE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el texto de entrada condiciona la generacion; no se especifica limite) |
| Tipos de cuantizacion | INT8 con dequantizacion constante en pesos elegibles del codificador de texto y generador; FP16 en el resto de pesos elegibles del generador y decodificador |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos en `onnx/`), tokenizador en la raiz del repositorio |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño TinyAudio-MF: un codificador de texto basado en ModernBERT procesa la descripcion textual, un generador MeanFlow realiza un unico paso de generacion sobre 87 frames latentes y un decodificador VAE convierte esos latentes en 88.200 muestras de audio mono a 44,1 kHz. La exportacion emplea los pesos originales en la revision 28e4c99 del repositorio de junxiliu y el codigo de referencia en el commit 216cdfd. La innovacion principal de esta version es la estrategia de cuantizacion mixta: los pesos matriciales elegibles del codificador de texto y del generador se almacenan en INT8 con dequantizacion constante, mientras que el resto de pesos elegibles del generador y del decodificador usan FP16, lo que reduce el tamano de descarga a unos 128 MB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El uso de un unico paso MeanFlow en lugar de un proceso de difusion iterativo es la decision de diseno que permite la generacion en un solo paso, adecuada para inferencia en navegador con latencia reducida.

## Capacidades

- Generacion de efectos de sonido de dos segundos a partir de descripciones textuales en ingles.
- Salida de audio mono a 44,1 kHz en formato WAV de 16 bits (en los ejemplos del navegador).
- Ejecucion en navegador mediante ONNX Runtime Web con WebGPU y respaldo en WASM.
- Carga del tokenizador incluido mediante `AutoTokenizer` de Transformers.js.
- Generacion en un solo paso (un paso MeanFlow), lo que reduce el coste computacional.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Efectos de sonido para videojuegos en el navegador: el modelo puede generar efectos como pasos sobre grava o lluvia contra una ventana directamente en el cliente, sin llamadas a servidor, gracias a su ejecucion con WebGPU y su tamano de 128 MB.
- Prototipado de interfaces de audio en aplicaciones web: desarrolladores que necesiten sonidos de retroalimentacion o ambiente pueden integrar el modelo en un flujo MageKit y generar variaciones a partir de descripciones textuales.
- Herramientas de diseno sonoro para creadores: un editor web podria ofrecer generacion de efectos de dos segundos bajo demanda, con la ventaja de que el modelo se ejecuta localmente y no expone datos del usuario.
- Demos educativas de IA generativa de audio: al caber en el navegador y requerir solo ONNX Runtime Web, es adecuado para talleres y articulos que muestren inferencia en el cliente.
- Generacion de sonidos de ambiente para aplicaciones de accesibilidad o meditacion: efectos cortos y repetibles generados a partir de texto, con latencia baja por el unico paso MeanFlow.
- Pruebas de integracion de pipelines ONNX en frontend: sirve como referencia tecnica para equipos que quieran validar la ejecucion de un pipeline texto-a-audio completo (codificador, generador y decodificador) con ONNX Runtime Web.
- Generacion de efectos para contenido multimedia de bajo coste: su licencia MIT permite incorporarlo en productos comerciales sin restricciones de uso, siempre que se respete la atribucion correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano de descarga de modelo y tokenizador es de unos 128 MB, lo que sugiere un consumo de memoria moderado en el navegador.
- GPU recomendadas: no se especifican modelos concretos; el modelo esta pensado para ejecutarse con WebGPU en el navegador y con WASM como respaldo.
- Compatibilidad con GPU de consumo: probable en equipos con soporte WebGPU, dado el reducido tamano del modelo, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM), y ejemplo de CPU empaquetado mediante `python generate.py` con las dependencias de `requirements.txt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| TinyAudio-MF 2s WebGPU ONNX (este) | no disponible | no disponible | MIT | ONNX | Texto-a-efectos de sonido de 2 s en navegador |
| TinyAudio (junxiliu/TinyAudio) | no disponible | no disponible | MIT | no disponible en la informacion | Modelo base de texto-a-audio |
| Alternativas de texto-a-audio de mayor tamano | no disponible | no disponible | variable | safetensors, GGUF, etc. | Generacion de audio de mayor duracion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- El modelo solo genera efectos de sonido de dos segundos; no esta disenado para audio de mayor duracion ni para musica.
- El idioma soportado es unicamente el ingles, lo que limita su uso con descripciones en castellano u otros idiomas.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de audio puede producir resultados inconsistentes o poco realistas segun la descripcion.
- Riesgo de alucinacion sonora: la salida puede no corresponder fielmente a la descripcion textual, especialmente con entradas ambiguas.
- La licencia MIT permite uso comercial, pero se debe conservar la atribucion a los autores de TinyAudio segun indica la model card.
- La ejecucion en navegador depende de la disponibilidad de WebGPU; en su ausencia se usa WASM, con posible impacto en el rendimiento.
- Transformers.js no ofrece actualmente un pipeline integrado de TinyAudio-MF, por lo que la integracion requiere leer `pipeline.json` y orquestar los grafos manualmente con ONNX Runtime.
- No hay informacion sobre el rendimiento en produccion ni sobre latencias reales en distintos dispositivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emojiiii98/magekit-tinyaudio-mf-2s-webgpu-onnx
- Modelo base TinyAudio: https://huggingface.co/junxiliu/TinyAudio
- Revision de pesos utilizada: https://huggingface.co/junxiliu/TinyAudio/tree/28e4c990d18044131e77e8528d5d79c3e7714891
- Codigo de referencia: https://github.com/junxi25liu/TinyAudio/tree/216cdfdcadbf16824b3716fd22e218221145696c
- Muestras de audio: samples/gravel-footstep.wav y samples/rain-on-window.wav (en el repositorio)
