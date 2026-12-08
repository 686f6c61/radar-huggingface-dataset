# bonsaiai/FLUX.2-klein-4B

## Resumen

FLUX.2-klein-4B es un modelo de generacion de imagenes texto-a-imagen desarrollado por Black Forest Labs, del que aqui se presenta una conversion especifica para unidades de procesamiento neuronal (NPU) publicada por el usuario bonsaiai. El modelo original es un Diffusion Transformer (DiT) de 3.900 millones de parametros que emplea un codificador de texto Qwen3-4B para leer las instrucciones y el VAE de FLUX.2 para decodificar la imagen, generando en tan solo 4 pasos sin guiado (guidance). Esta ficha describe la variante cuantizada y empaquetada para NPUs de AMD (XDNA2, Ryzen AI Strix Point y posteriores) y para el Neural Engine de Apple.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de difusion de casi 4B en hardware de consumo sin GPU dedicada, aprovechando la NPU integrada de portatiles y equipos de sobremesa modernos. Los archivos solo funcionan con la herramienta bonsaiai, no con transformers, llama.cpp ni ONNX, y el `config.json` incluido es un manifiesto propio de bonsaiai, no una configuracion de transformers. El repositorio pesa 25,4 GB e incluye exportaciones separadas para AMD y para Apple, con pesos cuantizados derivados del modelo original.

La licencia es Apache-2.0, la misma del modelo base, lo que facilita su uso comercial. Esta ficha se centra en la variante para NPU; para conocer el rendimiento y las capacidades completas del modelo original conviene consultar su propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con codificador de texto Qwen3-4B y VAE de FLUX.2 |
| Parametros totales | 3.900 millones (3,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos cuantizados (exportaciones LUT8; detalles exactos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | exportaciones propietarias de bonsaiai para NPU (`amd-xdna2`, `coreai`), no safetensors estandar ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer de la familia FLUX, con 3,9B de parametros y la misma forma que los modelos FLUX anteriores. La generacion de imagen se apoya en un codificador de texto Qwen3-4B que procesa el prompt y en el VAE de FLUX.2 para decodificar la representacion latente en imagen final. Una de las caracteristicas destacadas es que genera en 4 pasos sin guiado, lo que reduce el coste computacional por imagen y lo hace viable en hardware de baja potencia como las NPU.

La variante aqui descrita no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO); esos datos corresponden al modelo base de Black Forest Labs y no se detallan en esta model card. La conversion de bonsaiai consiste en exportar los pesos cuantizados a formatos especificos de NPU: una exportacion IRON para AMD XDNA2 y exportaciones Core AI para el Neural Engine de Apple, compiladas por adelantado para chips concretos (M1 a M5 y sus variantes) o compiladas en el primer uso si no existe carpeta para el chip. Tambien soporta edicion y composicion a partir de imagenes de referencia mediante el parametro `--image`.

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones de 1024 x 1024 y 512 x 512 dentro de la misma exportacion.
- Generacion en 4 pasos sin guiado, lo que reduce latencia y coste.
- Edicion de imagenes a partir de una imagen de referencia.
- Composicion a partir de dos o tres imagenes de referencia (a 512 x 512).
- Ejecucion en NPU de AMD Ryzen AI (XDNA2) y en el Neural Engine de Apple.
- No soporta tool calling ni funciones de agente; es un modelo puramente de generacion de imagen.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de imagenes en portatiles con NPU: un desarrollador puede generar borradores a 512 x 512 en unos 11 segundos en un M1, lo que permite iterar sobre conceptos visuales sin GPU dedicada.
- Edicion de imagenes sobre la marcha en equipos de sobremesa con Ryzen AI: partiendo de una imagen de referencia, el modelo produce una edicion en aproximadamente 1 minuto a 1024 x 1024, util para retoques en flujos de diseno.
- Composicion de escenas a partir de varias referencias: con dos o tres imagenes de entrada a 512 x 512 (47-56 s), adecuado para crear variaciones de producto o moodboards.
- Generacion de imagenes en entornos con restricciones de energia: al ejecutarse en NPU de bajo consumo, encaja en portatiles y equipos sin refrigeracion de GPU dedicada.
- Automatizacion de contenido visual en pipelines locales: la licencia Apache-2.0 y la ejecucion local permiten integrar la generacion en herramientas internas sin depender de servicios en la nube.
- Demostraciones y pruebas de concepto en macOS: con el Neural Engine y soporte desde macOS 27, se pueden montar demos de generacion de imagen en Macs de la gama M1 a M5 sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta tiempos de inferencia por plataforma:

| Plataforma | Tarea | Resolucion | Tiempo |
|---|---|---|---|
| AMD Ryzen AI NPU (XDNA2) | Texto a imagen | 1024 x 1024 | ~29 s |
| AMD Ryzen AI NPU (XDNA2) | Edicion desde 1 referencia | no disponible | ~1 min |
| AMD Ryzen AI NPU (XDNA2) | Composicion desde 2-3 referencias | 512 x 512 | 47-56 s |
| Apple Neural Engine (M1) | Texto a imagen | 1024 x 1024 | ~41 s |
| Apple Neural Engine (M1) | Texto a imagen | 512 x 512 | ~11 s |

## Requisitos de hardware

- Memoria minima de maquina: 8 GB tanto para AMD como para Apple segun la tabla del autor.
- Memoria en ejecucion: 3,9 GB en AMD XDNA2; 4,9 GB en Apple Neural Engine.
- Descarga y almacenamiento: 16 GB en AMD; 7,87 GB en Apple.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux comprobado, Windows mediante XRT aun no comprobado.
- Apple: Neural Engine de cualquier Mac con Core AI, macOS 27 o posterior; carpetas precompiladas para M1 (h13g), M2 (h14g), M3 (h15g), M4 (h16g), M5 (h17g) y sus variantes c/s/d.
- Despliegue: exclusivamente mediante la herramienta bonsaiai (`bonsaiai-image generate -m FLUX.2-klein-4B`); no compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput: ver tabla de benchmarks; no se proporcionan datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B (bonsaiai, NPU) | 3,9B | no disponible | ~29 s (AMD NPU, 1024x1024); ~41 s (M1, 1024x1024) | Apache-2.0 | Hugging Face, solo via bonsaiai |
| FLUX.2-klein-4B (original) | 3,9B | no disponible | no disponible en esta informacion | Apache-2.0 | Hugging Face (Black Forest Labs) |
| Alternativas de difusion para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre otros modelos de difusion optimizados para NPU en la informacion proporcionada para establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- Los archivos solo funcionan con la herramienta bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX, lo que limita su portabilidad.
- El `config.json` incluido no es una configuracion de transformers, sino un manifiesto propio de bonsaiai.
- En Windows con AMD la ejecucion mediante XRT no ha sido comprobada por el autor.
- En Apple, un Mac sin carpeta precompilada para su chip debe compilar la exportacion `coreai` en el primer uso, lo que anade latencia inicial.
- No se documentan sesgos, riesgo de alucinacion visual ni limitaciones de idioma en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base de Black Forest Labs.
- Al ser una conversion cuantizada, puede haber diferencias de calidad frente al modelo original; no se cuantifican en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su madurez en produccion no esta contrastada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/FLUX.2-klein-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
