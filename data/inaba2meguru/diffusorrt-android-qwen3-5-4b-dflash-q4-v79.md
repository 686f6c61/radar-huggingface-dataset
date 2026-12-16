# Inaba2Meguru/DiffusorRT-Android-Qwen3.5-4B-DFlash-Q4-V79

## Resumen

DiffusorRT-Android-Qwen3.5-4B-DFlash-Q4-V79 es un paquete de ejecucion compilado para Android del modelo borrador (draft) opcional DFlash, derivado de z-lab/Qwen3.5-4B-DFlash, publicado por el usuario Inaba2Meguru. No es un modelo autonomo: se trata del modelo borrador que acompana al pack DiffusorRT Android Qwen3.5-4B-Q4 y que no puede responder por si solo. Su funcion es acelerar la generacion mediante decodificacion especulativa sobre el modelo principal del pack.

El paquete contiene pesos cuantizados a 4 bits en formato simetrico (redondeado) a partir del checkpoint original, junto con binarios de contexto qnn.htp (QAIRT 2.45.0.260326) que ejecutan el modelo en la NPU Hexagon V79 de los telefonos Snapdragon 8 Elite (SM8750). El repositorio ocupa 1,6 GB e incluye el directorio `package/` con el paquete de ejecucion y el fichero `android-pack.json` para la integracion en la aplicacion DiffusorRT.

Su relevancia es acotada: es un artefacto de despliegue para un dispositivo y una aplicacion concretos, con licencia MIT, y no un checkpoint de Transformers ni una aplicacion independiente. El modelo base declarado es z-lab/Qwen3.5-4B-DFlash, fijado al commit 96899cc2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador DFlash derivado de Qwen3.5-4B-DFlash; se ejecuta como binarios de contexto qnn.htp) |
| Parametros totales | no disponible (el nombre del base indica 4B; el tamano del repo es 1,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit simetrica (redondeada) desde el checkpoint upstream |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | binarios de contexto qnn.htp (QAIRT 2.45.0.260326) para NPU Hexagon V79; no es un checkpoint de Transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base z-lab/Qwen3.5-4B-DFlash ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card solo indica que este repositorio contiene el modelo borrador opcional DFlash del pack DiffusorRT Android Qwen3.5-4B-Q4, con pesos requantizados a 4 bits de forma simetrica y redondeada a partir del checkpoint upstream.

El artefacto es un paquete de ejecucion compilado: los binarios qnn.htp se generan con QAIRT 2.45.0.260326 y solo funcionan en la NPU del SoC SM8750 (Hexagon V79). El paquete de ejecucion propio es distinto del del pack de iPhone. Los pesos originales y la atribucion proceden de z-lab/Qwen3.5-4B-DFlash en el commit 96899cc2, y los autores upstream conservan sus derechos.

## Capacidades

- Modelo borrador para decodificacion especulativa: acelera la generacion del modelo principal del pack DiffusorRT Android Qwen3.5-4B-Q4.
- No puede responder de forma autonoma; requiere el modelo principal del pack.
- Ejecucion en NPU Hexagon V79 del Snapdragon 8 Elite (SM8750) mediante binarios qnn.htp.
- Integracion en la aplicacion DiffusorRT mediante `android-pack.json`, que describe rutas, tamanos y SHA-256 de cada fichero.
- Generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes o capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Aceleracion de inferencia en movil: el modelo actua como borrador en decodificacion especulativa junto al modelo principal Qwen3.5-4B-Q4 del pack DiffusorRT Android, reduciendo la latencia de generacion en telefonos Snapdragon 8 Elite.
- Despliegue en aplicacion Android: se integra en la app DiffusorRT fijando el repositorio a un commit y leyendo `android-pack.json` para colocar cada fichero en `Android/data/ai.diffusorrt.phone/files/models/qwen35-4b-dflash-q4-v79/` con verificacion SHA-256.
- Ejecucion en NPU sin GPU: los binarios qnn.htp permiten ejecutar el borrador en la NPU Hexagon V79, liberando CPU y GPU del dispositivo para el modelo principal y la interfaz.
- Distribucion reproducible de paquetes: el manifiesto con rutas, tamanos y hashes permite empaquetar y verificar el artefacto en pipelines de build de la aplicacion.
- Pruebas de rendimiento por dispositivo: sirve para medir el impacto de la decodificacion especulativa en un SoC concreto; los resultados de hardware son especificos del dispositivo y del prompt.
- Referencia para portar modelos cuantizados a 4 bits a NPU Qualcomm: el paquete documenta el flujo de requantizacion simetrica y compilacion con QAIRT 2.45.0.260326 para Hexagon V79.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de hardware, cuando se reportan, son especificos del dispositivo y del prompt.

## Requisitos de hardware

- VRAM: no aplica; la ejecucion es en NPU Hexagon V79, no en GPU.
- GPU recomendadas: no disponible; no se ejecuta en GPU.
- Compatibilidad consumer: solo telefonos con Snapdragon 8 Elite (SM8750, Hexagon V79).
- Requisito de aplicacion: app DiffusorRT Android y el pack principal Qwen3.5-4B-Q4.
- Tamano en disco: repositorio de 1,6 GB; el manifiesto indica 0,94 GB descargados de un pack de iPhone para ciertos ficheros.
- Opciones de despliegue: binarios qnn.htp con QAIRT 2.45.0.260326; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (borradores de decodificacion especulativa empaquetados para NPU movil).

## Limitaciones y advertencias

- No es un modelo autonomo: no puede responder sin el modelo principal del pack DiffusorRT Android Qwen3.5-4B-Q4.
- Los binarios qnn.htp solo funcionan en la NPU del SoC SM8750 (Hexagon V79); no son portables a otros dispositivos.
- No es un checkpoint de Transformers ni una aplicacion; es un paquete de ejecucion compilado.
- Los pesos se requantizaron a 4 bits de forma simetrica y redondeada, lo que puede introducir perdida de precision frente al checkpoint upstream.
- El paquete de ejecucion es propio y no es intercambiable con el del pack de iPhone.
- Los resultados de rendimiento son especificos del dispositivo y del prompt.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: no disponible en la informacion proporcionada.
- Licencia MIT, con atribucion a los autores upstream de z-lab/Qwen3.5-4B-DFlash, que conservan sus derechos; revisar LICENSE y NOTICE.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado el 2026-11-23 y actualizado el 2026-11-29.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3.5-4B-DFlash-Q4-V79
- Modelo base: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Commit del modelo base: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash/tree/96899cc270945f554998309580b08a04a05a3187
