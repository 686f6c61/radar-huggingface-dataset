# bonsaiai/MOSS-SoundEffect-v2.0

## Resumen

MOSS-SoundEffect-v2.0 es un modelo de generacion de efectos de sonido a partir de texto (text-to-audio) desarrollado originalmente por OpenMOSS-Team. El repositorio que nos ocupa, publicado por bonsaiai, no es el modelo original sino una conversion cuantizada del mismo para su ejecucion sobre unidades de procesamiento neuronal (NPU): la NPU AMD Ryzen AI (arquitectura XDNA2, presentes en Strix Point y posteriores) y el Apple Neural Engine. El modelo genera hasta 30 segundos de audio mono a 48 kHz a partir de una descripcion textual.

La arquitectura combina tres componentes: un transformer de difusion (DiT) de 1.300 millones de parametros como generador, un codificador de texto Qwen3-1.7B en fp16 y un VAE DAC para la decodificacion al dominio de la onda. La licencia es Apache-2.0, tanto para el modelo original como para esta conversion derivada.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de sintesis de audio en hardware de consumo con NPU integrada (portatiles con Ryzen AI o Macs con Neural Engine) sin necesidad de GPU dedicada ni de realizar la conversion a mano. El repositorio incluye los artefactos ya exportados para cada backend, con tamanos que van de los 3 a los 5 GB en memoria durante la ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) + codificador de texto Qwen3-1.7B + VAE DAC |
| Parametros totales | 1.300 millones (DiT); el codificador de texto aporta 1.700 millones adicionales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LUT8 (DiT en Core AI), fp16 (codificador de texto y DAC); export IRON para AMD XDNA2 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, exportaciones propietarias IRON (amd-xdna2) y Core AI (coreai) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusion sobre latentes de audio: un transformer de difusion (DiT) de 1.300 millones de parametros genera la representacion latente del efecto de sonido condicionada por el texto de entrada, que se procesa con un codificador Qwen3-1.7B en fp16. La latente resultante se decodifica a onda mediante un VAE DAC. La salida es audio mono a 48 kHz de hasta 30 segundos.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion de decodificacion especulativa ni de atencion lineal. Lo que si es especifico de este repositorio es el proceso de conversion: el DiT se exporta en formato LUT8 para Core AI (1,43 GB) y el codificador de texto en fp16 (2,82 GB); para AMD se ofrece una exportacion IRON unica para Linux y Windows (6,83 GB). Las tablas de embeddings y el tokenizer se comparten entre backends en la carpeta `any` (0,69 GB y 0,01 GB respectivamente).

## Capacidades

- Generacion de efectos de sonido a partir de una descripcion textual, con duraciones de hasta 30 segundos.
- Salida de audio mono a 48 kHz.
- Condicionamiento por lenguaje natural mediante el codificador Qwen3-1.7B.
- Ejecucion sobre NPU AMD Ryzen AI (XDNA2) en Linux y, segun la model card, Windows a traves de XRT aunque sin verificar.
- Ejecucion sobre Apple Neural Engine en macOS 27 y posteriores, con compilacion anticipada por chip (M1 a M5 y variantes c/s/d).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking ni de vision ni de audio de entrada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Diseno de sonido para videojuegos: generar efectos puntuales (pasos, impactos, ambientes) a partir de descripciones textuales en la propia estacion de trabajo, sin depender de bibliotecas de samples ni de GPU dedicada.
- Postproduccion de audio para video: crear efectos de sala, foley sintetico o ambientes de hasta 30 segundos que se integren en la linea de tiempo de un editor, ejecutando el modelo en el portatil del editor con NPU.
- Prototipado rapido en estudios pequenos: iterar sobre variantes de un efecto describiendolo de distintas formas y escuchando el resultado en segundos, aprovechando que el modelo corre en hardware de consumo.
- Generacion de assets para experiencias interactivas: producir efectos bajo demanda en aplicaciones de realidad aumentada o instalaciones, donde el audio se sintetiza en el dispositivo en lugar de descargarse.
- Investigacion en sintesis de audio: usar el modelo como referencia o linea base en experimentos de generacion condicionada por texto, con la ventaja de que el checkpoint cuantizado ya esta listo para NPU.
- Educacion y demostraciones: mostrar en un aula o taller como un modelo de difusion genera audio, ejecutandolo en un Mac o en un portatil con Ryzen AI sin infraestructura de servidor.
- Automatizacion de catalogos de sonido: generar descripciones y efectos de relleno para completar librerias internas, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria durante la ejecucion: 5 GB en AMD Ryzen AI NPU (XDNA2) y 3 GB en Apple Neural Engine.
- Memoria minima de la maquina: 16 GB en ambos casos.
- Descarga: 6,83 GB para AMD XDNA2; 5,1 GB para Apple Neural Engine.
- GPU dedicadas: no aplica; el modelo esta empaquetado exclusivamente para NPU y no funciona con transformers, llama.cpp ni ONNX.
- Cabe en hardware de consumo: si, en portatiles con Ryzen AI (Strix Point o posterior) y en cualquier Mac con Core AI y macOS 27 o superior.
- Despliegue: exclusivamente mediante la herramienta `bonsaiai` (`bonsaiai-audio generate -m MOSS-SoundEffect-v2.0`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Despliegue |
|---|---|---|---|---|---|
| MOSS-SoundEffect-v2.0 (esta conversion) | 1,3B DiT + 1,7B texto | no disponible | audio 48 kHz mono, hasta 30 s | Apache-2.0 | solo NPU via bonsaiai |
| OpenMOSS-Team/MOSS-SoundEffect-v2.0 (original) | 1,3B DiT + 1,7B texto | no disponible | audio 48 kHz mono, hasta 30 s | Apache-2.0 | pesos originales, conversion manual |
| Otros modelos text-to-audio | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada con precision es frente al modelo original del que deriva: mismos componentes y misma licencia, pero este repositorio anade las exportaciones para NPU y elimina la necesidad de convertir los pesos. No se dispone de datos de benchmarks para establecer comparaciones de calidad con alternativas.

## Limitaciones y advertencias

- El modelo solo funciona con la libreria `bonsaiai`; no es compatible con transformers, llama.cpp ni ONNX, y el `config.json` incluido no es un fichero de configuracion de transformers.
- La ejecucion en Windows a traves de XRT figura como no verificada en la propia model card.
- La version para Apple Neural Engine requiere macOS 27 o posterior; en Macs sin carpeta especifica por chip, la compilacion se realiza la primera vez y anade tiempo de arranque.
- La cuantizacion LUT8 del DiT puede introducir perdida de calidad respecto a los pesos originales en fp16; no se documenta la magnitud de esa perdida.
- No se detallan sesgos conocidos ni tasas de alucinacion, aunque al tratarse de generacion de audio, el riesgo principal es producir efectos que no correspondan a la descripcion.
- No hay informacion sobre idiomas soportados por el codificador de texto, por lo que el comportamiento multilingue es incierto.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo original y de los componentes (Qwen3, DAC VAE) por si tuvieran condiciones adicionales.
- La fecha de creacion del repositorio (diciembre de 2026) y el hecho de que tenga cero descargas y cero likes implican que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/bonsaiai/MOSS-SoundEffect-v2.0
- Modelo original: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- Herramienta de ejecucion: https://github.com/shibukawa/bonsaiai
