# KelusInc/kani-models

## Resumen

Kani Models es una coleccion de modelos de lenguaje, vision y generacion 3D desarrollados por Kelus Corp. y publicados bajo licencia Apache 2.0 en un unico repositorio de Hugging Face. Todos los modelos se han entrenado desde pesos aleatorios ("from-scratch"), sin partir de pesos preentrenados de terceros, lo que los convierte en un caso poco habitual dentro del ecosistema open source.

El repositorio agrupa mas de veinte variantes organizadas por familia: la serie Otter (chat, hasta 306M de parametros y 24 capas en la version 4.13), la serie Cide (especializada en codigo, construida sobre la base de Otter 4.13), Kani Multilingual 8 (chat en 8 idiomas), Kani Pixels (generacion de imagenes de 64 px y upscalers a 1920x1080 en ONNX) y Kani Shape (generacion de modelos 3D en formato .glb). Ademas incluye Kani 2B Preview, un modelo base de 2.020M de parametros en bfloat16 para PyTorch, aun en entrenamiento.

Su relevancia radica en el enfoque: modelos pequenos, disenados para ejecutarse en el navegador mediante WebGPU y en aplicaciones de escritorio, con pesos en formatos ligeros (JSON + binario propio `b1`, ONNX y safetensors) y un flujo de entrenamiento abierto documentado en notebooks de Kaggle. El objetivo declarado es que escuelas, clubes o comunidades linguisticas puedan continuar el entrenamiento y publicar sus propias variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Otter/Cide); arquitectura concreta no detallada en la model card |
| Parametros totales | 306M (Otter 4.13, Cide 5.1); 2.020M (Kani 2B preview); resto de variantes sin cifra publicada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en formatos propios `b1.bin`, ONNX y safetensors en bfloat16) |
| Idiomas soportados | No disponible en metadatos; Kani Multilingual 8 declara chat en 8 idiomas (lista no publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | `b1.json` + `b1.bin` (lenguaje, codigo y 3D); ONNX + `model.json` (imagen); `model.safetensors` en bfloat16 (Kani 2B preview) |

## Arquitectura y entrenamiento

La model card indica que todos los modelos se entrenaron desde pesos aleatorios y que algunas versiones posteriores continuan el entrenamiento de una version anterior de la misma familia (por ejemplo, Cide 5.1 parte de la base de Otter 4.13, y Multilingual 8 continua Otter 4.12). Otter 4.13 tiene 306M de parametros y 24 capas. No se especifica el tipo exacto de atencion, la funcion de activacion, el tokenizador ni la composicion del dataset de entrenamiento.

El proyecto publica el codigo de entrenamiento, notebooks de Kaggle y pruebas en el repositorio de GitHub `KelusIDE/KelusModelB1`, con la intencion de que terceros puedan continuar el entrenamiento en GPU y TPU gratuitas de Kaggle. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el numero de tokens de entrenamiento. Kani Pixels v4 utiliza Otter 4.13 congelado como codificador de prompts para la generacion de imagenes.

## Capacidades

- Generacion de texto conversacional (serie Otter, versiones 4.3 a 4.13).
- Generacion de codigo (serie Cide, versiones 2 a 5.1), orientada a asistencia de programacion en el IDE de Kelus.
- Chat multilingue en 8 idiomas (Kani Multilingual 8, en fase piloto).
- Generacion de imagenes de 64 px a partir de texto (Kani Pixels v4, ONNX).
- Escalado de imagenes hasta 1920x1080 en dos etapas (Kani Pixels Upscalers 1, ONNX).
- Generacion de modelos 3D en formato .glb (Kani Shape 1 y 2).
- Ejecucion en navegador mediante WebGPU y en aplicaciones de escritorio.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Asistente de chat integrado en navegador: Otter 4.13 (308 MB) puede cargarse via WebGPU para conversaciones locales sin enviar datos a un servidor, adecuado para entornos educativos con requisitos de privacidad.
- Autocompletado y asistencia de codigo en IDE: Cide 5.1, entrenado sobre la base de Otter 4.13, esta pensado para integrarse en el IDE de Kelus y servir como asistente local de programacion.
- Chat multilingue para comunidades linguisticas: Kani Multilingual 8 (206 MB) cubre 8 idiomas y puede afinarse con datos propios siguiendo el flujo del repositorio.
- Generacion de miniaturas e ilustraciones rapidas: Kani Pixels v4 produce imagenes de 64 px a partir de texto, utiles como avatares o iconos, y los upscalers las amplian hasta 1920x1080.
- Creacion de assets 3D basicos: Kani Shape 2 (20 MB) genera modelos .glb para prototipado rapido en herramientas de modelado o motores de juego.
- Educacion y experimentacion en IA: el flujo de entrenamiento abierto (notebooks de Kaggle, pruebas `kelus/standard_eval.py`) permite a estudiantes continuar modelos y medir cambios.
- Despliegue en aplicaciones de escritorio: los formatos ligeros (`b1.bin` de 20 a 308 MB) facilitan la distribucion embebida en apps de escritorio sin dependencias de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia por tamano de pesos: Otter 4.13 y Cide 5.1 ocupan 308 MB; Multilingual 8, 206 MB; Seal 3, 35 MB; Shape 2, 20 MB; Kani 2B preview, 4,0 GB en bfloat16 (unos 4 GB de VRAM en inferencia sin cuantizar).
- GPU recomendadas: no disponible. El diseno apunta a ejecucion en navegador con WebGPU, lo que implica compatibilidad con GPU de consumo con soporte WebGPU.
- Cabe en GPU de consumo: si, todas las variantes salvo Kani 2B preview, que requiere aproximadamente 4 GB de VRAM.
- Opciones de despliegue: navegador via WebGPU, aplicaciones de escritorio de Kelus, ONNX Runtime (modelos de imagen), PyTorch (Kani 2B preview). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kani Otter 4.13 | 306M | No disponible | Apache 2.0 | Hugging Face (KelusInc/kani-models) |
| Kani 2B preview | 2.020M | No disponible | Apache 2.0 | Hugging Face (KelusInc/kani-models) |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los propios autores advierten de que son modelos pequenos y experimentales que cometen errores; no deben usarse para ayuda medica, legal o de crisis.
- El codigo generado por Cide puede ser incorrecto o inseguro y debe revisarse antes de ejecutarlo.
- Kani 2B preview sigue en entrenamiento y es demasiado grande para ejecutarse en navegador.
- Kani Multilingual 8 esta en fase piloto y tiene su propio `NOTICE` y `LICENSING.md`, con terminos adicionales a la licencia Apache 2.0.
- Los datasets de terceros usados en el entrenamiento conservan sus propios terminos, listados en el archivo `NOTICE`.
- No se documentan sesgos conocidos, limites de contexto ni riesgos de alucinacion especificos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener los creditos del archivo `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/KelusInc/kani-models
- Sitio del proyecto: https://kani.kelus.org
- Codigo de entrenamiento y notebooks: https://github.com/KelusIDE/KelusModelB1
