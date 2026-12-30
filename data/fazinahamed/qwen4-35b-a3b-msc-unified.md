# fazinahamed/Qwen4-35B-A3B-MSC-Unified

## Resumen

Mosaic Unified es una distribucion cuantizada y empaquetada del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por Qwen y adaptado por el usuario fazinahamed para ejecutarse en equipos locales modestos. El objetivo del proyecto no es crear un modelo nuevo, sino ofrecer una via practica para correr un MoE de 35B en PCs con 12 GB de VRAM o Macs de 16 GB de memoria unificada, combinando pesos GGUF con un backend propio (Mosaic) que reparte la carga entre GPU y RAM del sistema.

La clave tecnica es la relacion parametros totales/activos del Qwen4-35B-A3B: aunque el modelo tiene decenas de miles de millones de parametros, solo activa aproximadamente 3B por token, lo que permite cargar las filas necesarias desde una tabla de consulta separada de 21,76 GB en lugar de mantener todos los pesos en memoria de video. Para la variante Apple silicon se ofrece un flujo MLX con streaming de pesos Q4 y un conjunto de pesos de 31,3 GB.

El repositorio esta etiquetado como cuantizacion de Qwen/Qwen4-35B-A3B con licencia Apache 2.0, incluye artefactos GGUF (33,45 GB) y MLX, y se distribuye como una "release" versionada (window-9.6) con scripts de instalacion, comprobacion de integridad y servidor compatible con endpoints tipo OpenAI en localhost. Es relevante porque demuestra como un MoE grande puede ejecutarse en hardware de consumo con un esquema de memoria hifrido, algo que interesa a desarrolladores que quieren inferencia local sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos Hub); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (segun la model card) |
| Longitud de contexto | Configurable por script: 4K, 8K (valor por defecto en los ejemplos de la guia) |
| Tipos de cuantizacion | GGUF cuantizado (imatrix), MLX Q4 con streaming de pesos; no se detallan los niveles exactos (Q4_K, Q5_K, etc.) |
| Idiomas soportados | No disponible (el campo de idiomas del Hub esta vacio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (33,45 GB), MLX (31,3 GB), mas scripts y binarios de backend |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer MoE de Qwen en el que el total de parametros supera ampliamente los activos por token (del orden de 3B activos segun la model card). Mosaic Unified no reentrena el modelo: parte del checkpoint original y produce artefactos cuantizados. El autor menciona el uso de imatrix para la cuantizacion GGUF (importante en MoE porque permite asignar precision de forma desigual a expertos con distinta importancia).

El componente tecnico propio del repositorio es el backend Mosaic, que en lugar de volcar todos los pesos en VRAM mantiene en GPU una parte y consulta en RAM las filas de expertos que necesita cada token desde una tabla de 21,76 GB. La guia tambien menciona soporte de "MTP" en las etiquetas (probablemente multi-token prediction) y un "expert cache" opcional que mejora el rendimiento en serial decode. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en un servidor HTTP local compatible con endpoints.
- Razonamiento y resolucion de problemas matematicos (la model card lo sugiere explicitamente).
- Preguntas sobre archivos locales ("ask questions about your files"), con flujo de chat con documento en la variante MLX.
- Modo MoE con activacion dispersa para reducir coste por token en hardware de consumo.
- Decodificacion especulativa o multi-token prediction disponible en etiquetas (mtp), segun se desprende del nombre, sin detalles de implementacion en la informacion disponible.
- Compatibilidad con backends CUDA, Vulkan y HIP/ROCm en Linux y Windows (experimental en AMD y Windows nativo).
- Integracion con aplicaciones de chat locales mediante servidor en localhost.

## Casos de uso

- Asistente de preguntas sobre documentacion local: el backend permite lanzar un servidor en localhost y consultar archivos propios; el flujo "relay" de la variante MLX arranca chat con un documento como contexto.
- Razonamiento matematico asistido en escritorio: el modelo esta orientado a resolver problemas de matematicas y el reparto GPU/RAM permite usarlo en portatiles con GPU de 8-12 GB.
- Desarrollo con agentes de codigo locales: el endpoint HTTP permite conectar IDEs y agentes que invocan el modelo sin enviar datos a la nube.
- Prototipado de aplicaciones MoE en investigacion: sirve como banco de pruebas para medir impacto de offload GPU/RAM y caches de expertos en un MoE de ~35B.
- Inferencia en Mac con memoria unificada: la variante MLX con streaming Q4 reduce el requisito a 16 GB de memoria unificada, util para desarrolladores en Apple silicon.
- Servicio interno de chat sin GPU dedicada: un equipo con RTX 3060 de 12 GB y 32 GB de RAM puede servir el modelo en local como alternativa a APIs de pago.
- Experimentacion con backends AMD: el soporte Vulkan/HIP permite probar el modelo en GPUs RDNA en Linux, algo poco comun en modelos de este tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si reporta una medicion de velocidad en un equipo concreto:

| Configuracion | Metrica | Resultado |
|---|---|---|
| RTX 3060 12 GB VRAM + 32 GB RAM | Velocidad mediana de generacion (sin cache de expertos) | 35,24 tokens/s |
| RTX 3060 12 GB VRAM + 32 GB RAM | Velocidad mediana con expert cache (serial decode) | 48,80 tokens/s |
| Mismo equipo | Fidelidad de respuestas | 8 de 8 respuestas de 100 tokens coincidieron exactamente con el baseline serial |

## Requisitos de hardware

- VRAM: 12 GB recomendado en NVIDIA con 32 GB de RAM del sistema; hay un perfil "small" para GPUs de 4-6 GB con offload a CPU y contexto de 4K y drafting desactivado.
- Disco: 40 GB libres recomendados; los pesos GGUF ocupan 33,45 GB y los MLX 31,3 GB.
- Memoria unificada: Apple silicon con 16 GB como minimo para la variante MLX con streaming Q4.
- GPUs mencionadas: NVIDIA con CUDA (Linux/WSL2), AMD RDNA con Vulkan o HIP, Apple silicon con Metal/MLX; Windows nativo aun esta pendiente de validacion.
- Opciones de despliegue: backend Mosaic sobre llama.cpp (llama-server), servidor local en http://127.0.0.1:8080, flujo MLX HyperStream en Mac, y scripts propios (mosaic.sh y mosaic.cmd) para planificacion, compilacion, descarga y verificacion.
- Throughput: 35,24 a 48,80 tokens/s en RTX 3060 segun la model card; no se publica latencia ni throughput para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mosaic Unified (Qwen4-35B-A3B cuantizado) | ~35-56B totales / ~3B activos | 4K-8K configurable | GGUF, MLX | Apache 2.0 | Backend propio con offload GPU/RAM y cache de expertos |
| Qwen/Qwen4-35B-A3B (base) | ~35B / ~3B activos | No disponible en esta ficha | Safetensors originales (previsible) | Apache 2.0 | Modelo de referencia sin cuantizacion ni scripts de despliegue local |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No hay datos suficientes en la informacion proporcionada para una comparativa fiable |

## Limitaciones y advertencias

- Es una cuantizacion de un modelo ajeno: la calidad final depende del esquema de cuantizacion y del modelo base, y puede degradarse respecto al checkpoint original.
- Los metadatos del Hub indican 56.376.690.560 parametros totales, mientras que el nombre del proyecto habla de 35B; el autor no explica la discrepancia en la informacion disponible.
- El soporte en Windows nativo esta pendiente de pruebas segun la model card; AMD es experimental.
- El contexto practico recomendado es de 8K (o 4K en GPUs pequenas), muy por debajo de los modelos actuales de contexto largo.
- No se declaran idiomas soportados, por lo que la cobertura multilingue es desconocida y probablemente heredada del Qwen4 base.
- Riesgo de alucinacion heredado del modelo base; el sistema no incluye verificacion factual.
- La model card advierte que un ZIP antigua para Mac estaba marcado como inseguro por Hugging Face y recomienda no abrirlo; conviene usar las descargas por fichero individual con comprobacion SHA256.
- Los scripts de instalacion ejecutan codigo de terceros y compilan backends; revisar antes de ejecutar en entornos sensibles.
- Licencia Apache 2.0 con atribucion al proyecto Qwen; conviene conservar los avisos de licencia al redistribuir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fazinahamed/Qwen4-35B-A3B-MSC-Unified
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de instalacion (GUIDE.md) y guia portable (PORTABLE.md) referenciadas en la model card dentro del propio repositorio
- Documentacion HyperStream para Apple silicon (mlx/HYPERSTREAM.md) dentro del repositorio
- Documentacion del expert cache (multicast/README.md) dentro del repositorio
- Binarios de llama.cpp para Windows: https://github.com/ggml-org/llama.cpp/releases
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
