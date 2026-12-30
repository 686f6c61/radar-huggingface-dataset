# HarleyCooper/INTELLECT-4-Substrate-Store

## Resumen

INTELLECT-4-Substrate-Store es un paquete de pesos cuantizados en formato SUBI4ST v1, publicado por el usuario HarleyCooper, destinado al motor Substrate para ARM64 y pensado para ejecutarse en una Raspberry Pi 5. No es un modelo entrenado desde cero: deriva del INTELLECT-4 en BF16 de Prime Intellect, que a su vez se basa en DeepSeek-V4-Flash-Base, y conserva la naturaleza de mezcla de expertos (MoE) del original.

El paquete ocupa 48,3 GB en el repositorio y se publica bajo licencia MIT. La model card indica explícitamente que el ensamblaje está en curso ("Staging in progress") y que los usuarios deben esperar al manifiesto verificado y a las instrucciones de ensamblaje antes de descargar. Existe además un archivo GGUF en BF16 del mismo autor, disponible por separado.

Su relevancia radica en el objetivo declarado: llevar un modelo MoE de gran tamano a un entorno de placa ARM64 de bajo consumo mediante cuantizacion agresiva y un formato propio. La ausencia de especificaciones detalladas en la informacion disponible limita la evaluacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), heredada de DeepSeek-V4-Flash-Base via INTELLECT-4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion propia del formato SUBI4ST v1 (sin detalle de bits disponibles) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SUBI4ST v1 (paquete de pesos cuantizados para el motor Substrate ARM64); existe archivo GGUF en BF16 separado |

## Arquitectura y entrenamiento

La arquitectura subyacente es una mezcla de expertos (MoE) procedente de Prime Intellect INTELLECT-4, construida sobre DeepSeek-V4-Flash-Base. El repositorio no documenta el numero de expertos, la dimension de capas, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla el proceso de cuantizacion aparte de la etiqueta "SUBI4ST v1".

La innovacion tecnica declarada no esta en el entrenamiento, sino en el formato y el motor de ejecucion: un almacen de pesos cuantizados disenado para el motor Substrate sobre ARM64, con la Raspberry Pi 5 como plataforma objetivo. No se publican detalles sobre la decodificacion, el esquema de cuantizacion por expertos o los metodos de fusion de pesos.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base INTELLECT-4 (capacidades concretas no documentadas en la model card).
- Naturaleza MoE con activacion dispersa de expertos, lo que en principio reduce el coste de inferencia respecto a modelos densos del mismo tamano.
- Ejecucion orientada a ARM64 mediante el motor Substrate.
- El modelo card no documenta soporte de tool calling, function calling, modo thinking, vision, audio, agentes ni capacidades multilingues especificas.

## Casos de uso

- Despliegue en Raspberry Pi 5 como servidor local de inferencia: el paquete esta construido especificamente para el motor Substrate en ARM64, lo que permite ejecutar un MoE cuantizado en una placa de bajo consumo sin GPU dedicada.
- Prototipado de asistentes conversacionales locales: util para desarrolladores que quieren un asistente de texto privado en un dispositivo sin conexion a la nube, aprovechando la licencia MIT.
- Investigacion sobre cuantizacion de MoE en hardware restringido: sirve como referencia para estudiar el formato SUBI4ST v1 y comparar su comportamiento frente al archivo GGUF en BF16.
- Evaluacion de motores de inferencia ARM64: el paquete permite probar el motor Substrate con un modelo real y medir throughput y consumo en placas SBC.
- Educacion y laboratorios: al ser MIT y ejecutarse en hardware economico, es adecuado para talleres sobre inferencia cuantizada y formatos de pesos.
- Benchmarking comparativo de cuantizacion: comparar la calidad de salida del paquete SUBI4ST v1 frente al GGUF en BF16 para cuantificar la perdida introducida por la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 48,3 GB, lo que exige almacenamiento NVMe o tarjeta de gran capacidad en la Raspberry Pi 5 (la RAM maxima de la placa es de 8 o 16 GB, por lo que sera necesario streaming de pesos desde disco).
- Plataforma objetivo declarada: Raspberry Pi 5 con ARM64 y el motor Substrate.
- VRAM estimada: no disponible (no se indica si el paquete esta pensado para ejecucion parcial en RAM o streaming desde almacenamiento).
- GPU recomendadas para infraestructura equivalente: no disponible; no se documenta el uso de A100, H100 ni RTX.
- Opciones de despliegue: motor Substrate (formato SUBI4ST v1); existe un archivo GGUF en BF16 del mismo autor para otros runtime, aunque sin rutas de despliegue documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HarleyCooper/INTELLECT-4-Substrate-Store | no disponible | no disponible | SUBI4ST v1 | MIT | Hugging Face (staging) |
| HarleyCooper/INTELLECT-4-BF16-GGUF | no disponible | no disponible | GGUF BF16 | no disponible | Hugging Face |
| PrimeIntellect/INTELLECT-4-BF16 | no disponible | no disponible | BF16 | no disponible | Hugging Face |
| DeepSeek-V4-Flash-Base | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los datos de parametros, contexto y licencias de los modelos comparables no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el proceso de publicacion esta "en curso" y recomienda esperar al manifiesto verificado y a las instrucciones de ensamblaje antes de descargar; el paquete puede estar incompleto o sin verificar.
- No se documentan los parametros totales y activos, la longitud de contexto ni los idiomas soportados, lo que impide evaluar su idoneidad para produccion.
- La cuantizacion agresiva orientada a una placa ARM64 implica riesgo de perdida de precision y degradacion en tareas de razonamiento o codigo; no se aportan evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion: desconocido, sin datos del autor.
- Sesgos conocidos: no documentados.
- La licencia MIT se declara en la model card, pero el modelo base (PrimeIntellect/INTELLECT-4-BF16 y DeepSeek-V4-Flash-Base) puede tener condiciones propias que conviene revisar antes de uso comercial.
- La ejecucion en Raspberry Pi 5 con un repositorio de 48,3 GB requiere almacenamiento de alta velocidad y puede implicar latencias elevadas por el streaming de pesos.
- El motor Substrate y el formato SUBI4ST v1 son especificos del autor; la portabilidad a otros runtimes no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HarleyCooper/INTELLECT-4-Substrate-Store
- Archivo GGUF del mismo autor: https://huggingface.co/HarleyCooper/INTELLECT-4-BF16-GGUF
- Modelo base Prime Intellect: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Modelo DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
