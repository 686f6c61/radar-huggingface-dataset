# garlic-llm/garlic-llm-ps4

## Resumen

Garlic LLM for PS4 es una aplicacion homebrew para PlayStation 4 que ejecuta modelos de lenguaje de forma completamente local y sin conexion a internet, aprovechando la GPU de la propia consola. El proyecto, desarrollado por garlic-llm (repositorio de Leonardo Alegria bajo GPLv3), empaqueta Qwen3.5-9B (cuantizado mayoritariamente a 4 bits) y Ternary Bonsai 2.5 27B (construido a partir de Qwen3.8-27B, con pesos ternarios) junto con modulos de voz: Chatterbox Multilingual y Chatterbox-Turbo para texto a voz, y Parakeet TDT 0.6B v3 y Nemotron 3.5 ASR para reconocimiento de voz.

El modelo base de generacion de texto es Qwen3.5-9B, un transformer denso de 9.000 millones de parametros con una ventana de contexto de 65.000 tokens en la variante 9B y 32.000 tokens en la variante 27B. La relevancia del proyecto es inusual: demuestra inferencia de LLM en hardware de consumo cerrado (una consola de 2013) con velocidades de hasta 41 tokens/s en PS4 base/Slim y hasta 60 tokens/s en PS4 Pro, ademas de dictado multilingue, conversacion por voz y ejecucion de codigo MicroPython generado por el modelo.

La ficha describe el paquete tal como se distribuye en Hugging Face (30,6 GB de repositorio, tres paquetes .pkg de 6,0, 6,8 y 12,1 GB), no un modelo entrenado desde cero: se trata de una integracion de modelos preexistentes convertidos a formatos propietarios de la aplicacion. Creado el 11 de noviembre de 2026 y actualizado el 4 de diciembre de 2026, cuenta con 29 likes y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B); pesos ternarios (Ternary Bonsai 2.5 27B) |
| Parametros totales | 9.000 millones (9B) / 27.000 millones (27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.000 tokens (9B) / 32.000 tokens (27B) |
| Tipos de cuantizacion | 4 bits mayoritariamente (9B); ternaria segun publicacion original (27B) |
| Idiomas soportados | en, es, pt, ru, it, fr, de, ar, ja (voz); texto segun Qwen3.5-9B |
| Licencia | Mixta: codigo GPLv3, Qwen3.5-9B Apache-2.0, Ternary Bonsai 2.5 27B Apache-2.0, Chatterbox MIT, Parakeet CC-BY-4.0, Nemotron OpenMDW-1.1 |
| Formato de pesos | Formatos propietarios de la aplicacion (no compatibles con otros runtimes); paquetes .pkg |
| Tamano del repositorio | 30,6 GB |
| Version | 1.22 |
| Requisitos de consola | PS4, PS4 Slim o PS4 Pro con GoldHEN (firmware 9.00 a 14.02) |
| Espacio libre | 6 GB (9B), 7 GB (27B), 12 GB (ambos), el doble si se copia el paquete al disco interno |

## Arquitectura y entrenamiento

El proyecto no entrena modelos nuevos: integra y convierte modelos existentes. El motor de texto principal es Qwen3.5-9B de Alibaba Qwen, un transformer denso de 9.000 millones de parametros con pesos cuantizados mayoritariamente a 4 bits para caber en el presupuesto de memoria de la PS4. La segunda opcion es Ternary Bonsai 2.5 27B, de Prism ML, construido a partir de Qwen3.8-27B de Alibaba Cloud y distribuido con pesos ternarios tal como se publicaron, creado con la herramienta Bonsai de Prism ML. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que el autor no la incluye en la model card.

La innovacion tecnica del paquete es de despliegue, no de entrenamiento: la aplicacion convierte todos los modelos a formatos propios, ejecuta la inferencia en la GPU de la consola y anade capas de voz (Chatterbox para sintesis, Parakeet y Nemotron para reconocimiento), un modo Python que escribe MicroPython y lo ejecuta en la consola, y un modo de razonamiento previo a la respuesta desactivado por defecto. La velocidad medida es de hasta 41 tokens/s en texto y hasta 49 tokens/s en codigo con el 9B en PS4 base/Slim, y hasta 17 tokens/s con el 27B; en PS4 Pro el 9B alcanza 60 tokens/s en el modo nativo de la consola y el 27B unos 20 tokens/s.

## Capacidades

- Generacion de texto conversacional con Qwen3.5-9B (hasta 41 tokens/s, 65K de contexto) y con Ternary Bonsai 2.5 27B (hasta 17 tokens/s, 32K de contexto).
- Razonamiento previo a la respuesta mediante modo think, desactivado por defecto.
- Generacion de codigo y ejecucion del mismo: el 9B escribe MicroPython y la consola lo ejecuta (modo Python, solo en el 9B).
- Conversacion por voz con Chatterbox Multilingual y Chatterbox-Turbo en ingles, espanol, portugues, ruso, italiano, frances, aleman, arabe y japones (solo el 9B).
- Dictado mediante Parakeet TDT 0.6B v3 en 25 idiomas europeos y Nemotron 3.5 ASR en arabe, japones, coreano, chino, turco y vietnamita.
- Servidor de chat web accesible desde el navegador de un movil en la direccion de la consola.
- API compatible con OpenAI, con soporte de herramientas (tool calling).
- Interfaz configurable: idioma de la interfaz y del dictado, 16 temas de color, instrucciones iniciales del sistema, duracion del razonamiento, modo PS4 Pro.
- El modelo 27B escucha (dictado) pero no habla ni ejecuta Python.

## Casos de uso

- Asistente conversacional offline en el salon: la aplicacion se instala como homebrew y funciona sin PC ni internet, con lo que se puede mantener una conversacion multi-turno de hasta 65K tokens con el 9B sin depender de servicios en la nube.
- Dictado multilingue en la consola: Parakeet TDT 0.6B v3 cubre 25 idiomas europeos y Nemotron 3.5 ASR anade arabe, japones, coreano, chino, turco y vietnamita, util para transcribir notas de voz o entradas de texto sin teclado.
- Practica de conversacion hablada en nueve idiomas: la combinacion de Chatterbox (texto a voz) y el dictado permite mantener dialogos hablados en ingles, espanol, portugues, ruso, italiano, frances, aleman, arabe y japones, adecuado para aprendizaje de idiomas.
- Prototipado de scripts en MicroPython: el 9B escribe codigo y la consola lo ejecuta directamente, lo que sirve para experimentar con automatizacion o calculo sin salir del entorno de la consola.
- Servidor de chat para dispositivos de la red local: al abrir la direccion de la consola en el navegador de un movil se accede a un chat web; la API compatible con OpenAI permite conectar clientes y herramientas existentes.
- Evaluacion de modelos en hardware restringido: investigadores pueden comparar el rendimiento del 9B cuantizado a 4 bits y del 27B ternario en la misma GPU de consola, con velocidades de 41-60 tokens/s y 17-20 tokens/s respectivamente.
- Uso educativo y de demostracion: el paquete con ambos modelos (12,1 GB) permite alternar entre ellos desde Ajustes, util para talleres sobre inferencia local y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta velocidades de inferencia medidas en consola:

| Metrica | 9B (PS4 base/Slim) | 9B (PS4 Pro) | 27B (PS4 base/Slim) | 27B (PS4 Pro) |
|---|---|---|---|---|
| Texto | hasta 41 tokens/s | hasta 60 tokens/s | hasta 17 tokens/s | unos 20 tokens/s |
| Codigo | hasta 49 tokens/s | no disponible | no aplica (sin modo Python) | no aplica |
| Contexto | 65K tokens | 65K tokens | 32K tokens | 32K tokens |

## Requisitos de hardware

- Hardware objetivo: PlayStation 4, PS4 Slim o PS4 Pro con GoldHEN, en firmware 9.00, 9.04, 11.00, 11.52, 12.02, 12.50, 13.50, 13.52, 14.00 o 14.02.
- Espacio en disco: 6 GB para el paquete 9B, 7 GB para el 27B y 12 GB para el paquete con ambos; el doble si se copia el paquete al disco interno antes de instalar.
- VRAM: no disponible como cifra; la inferencia usa la GPU de la consola y los pesos del 9B estan cuantizados mayoritariamente a 4 bits.
- GPU de PC: no aplica; los pesos estan en formatos propios y no son utilizables con otros runtimes (vLLM, llama.cpp, Ollama, TGI no son opciones de despliegue para este paquete).
- Despliegue: instalacion del paquete .pkg mediante Settings > Debug Settings > Game > Package Installer; actualizacion instalando el paquete nuevo sobre el anterior.
- Latencia y throughput: los indicados en la tabla de rendimiento; medidos en PS4 base/Slim y PS4 Pro.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni de otros proyectos de inferencia de LLM en consola que permitan una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Los pesos estan convertidos a formatos propietarios de la aplicacion y no son utilizables con otros runtimes; el paquete no sirve como modelo generico fuera de la PS4.
- Requiere una consola con GoldHEN y un firmware concreto; no funciona en hardware sin jailbreak ni en otras plataformas.
- El 27B no habla ni ejecuta Python; solo el 9B ofrece conversacion por voz y modo Python.
- El modo think esta desactivado por defecto y aumenta la latencia; el 27B razona mejor pero a menor velocidad (hasta 17 tokens/s en PS4 base/Slim).
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de calidad en la informacion disponible; deben asumirse los sesgos y riesgos de los modelos base (Qwen3.5-9B, Qwen3.8-27B).
- La licencia es mixta: el codigo de la aplicacion es GPLv3, pero cada modelo conserva su licencia (Apache-2.0, MIT, CC-BY-4.0, OpenMDW-1.1); el uso comercial exige revisar cada una por separado.
- El proyecto no esta afiliado ni respaldado por Sony Interactive Entertainment; PlayStation y PS4 son marcas de sus propietarios.
- El repositorio de Hugging Face registra 0 descargas en la fecha de consulta, por lo que no hay evidencia de adopcion ni de incidencias reportadas por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/garlic-llm/garlic-llm-ps4
- Sitio web: https://garlicllm.dev
- Codigo fuente (GPLv3): https://github.com/leonardo-alegria/garlic-llm
- Modelo base de texto: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Reconocimiento de voz: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Reconocimiento de voz en streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
