# ayanoby/hexanima-qwen-packs

## Resumen

HexAnima Qwen Packs es un paquete de pesos convertidos y cuantizados para ejecutar un pipeline completo de generación y edición de imágenes sobre la NPU Hexagon de los SoC Qualcomm Snapdragon 8 Gen 1 y 8+ Gen 1 en dispositivos Android. Lo desarrolla el autor independiente ayanoby dentro del proyecto HexAnima, y no es un modelo entrenado desde cero: empaqueta el modelo de difusión Qwen-Image-2.1-Turbo (en formato GGUF Q5_K_S, procedente de Unsloth), el adaptador de destilación de 4 pasos Lightning v2-RL de lightx2v, el codificador de texto y torre de visión Qwen3-VL-8B-Instruct y el VAE de Qwen-Image-2.1, todo recompilado para el backend NPU Hexagon.

El problema que resuelve es la ausencia de toolchains maduras para llevar modelos de difusión de gran tamaño a la NPU de móviles Android: el paquete incluye los grafos y contextos específicos que la aplicación HexAnima descarga y verifica por sha256 mediante un `manifest.json`. Por tanto, estos pesos no son interoperables con otras herramientas (no funcionan en diffusers, ComfyUI ni llama.cpp), sino que están atados a la app propietaria del proyecto.

Es relevante ahora porque demuestra una vía práctica de inferencia local de text-to-image de alta calidad en hardware móvil de 2022-2023, con un peso total de unos 14,3 GB distribuidos entre codificador de texto (6,2 GB), DiT (6,4 GB), torre de visión (0,9 GB) y VAE. La licencia es Qwen Research License, de uso exclusivamente no comercial, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion: DiT (Qwen-Image-2.1-Turbo) + VAE + codificador de texto/torre de vision Qwen3-VL-8B-Instruct; adaptador Lightning v2-RL de 4 pasos |
| Parametros totales | no disponible (el paquete pesa 14,3 GB en total) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_S GGUF en el DiT base; empaquetado v2 con tiles 4-bit sin perdida para tensores Q4_K y 8-bit para el resto; pesos del codificador de texto y torre de vision no detallados |
| Idiomas soportados | no disponible (el codificador Qwen3-VL-8B-Instruct es multilingue, pero la model card no declara idiomas) |
| Licencia | qwen-research-license (uso no comercial); el codificador de texto es Apache-2.0 |
| Formato de pesos | binarios/contextos propietarios para NPU Hexagon, descargados via manifest.json con verificacion sha256; no compatible con otras herramientas |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: compone y convierte pesos existentes. El núcleo generativo es Qwen-Image-2.1-Turbo, un transformer de difusión (DiT) para text-to-image, en su variante GGUF Q5_K_S publicada por Unsloth. Sobre él se aplica el adaptador Lightning v2-RL de lightx2v, que destila el muestreo a 4 pasos, reduciendo drásticamente el número de evaluaciones del DiT necesarias por imagen. El VAE de Qwen-Image-2.1 se encarga de la codificación y decodificación latente.

La parte de comprensión multimodal recae en Qwen3-VL-8B-Instruct, que actúa como codificador de texto y torre de visión; esta pieza se distribuye bajo Apache-2.0, mientras que el transformer, el adaptador Lightning y el VAE quedan bajo Qwen Research License. La conversión a Hexagon NPU incluye contextos precompilados, embeddings de tokens y "glue" específico del backend. No se detallan en la model card los datos de entrenamiento originales, el número de tokens, ni si hubo RLHF o DPO; esa información correspondería a las fichas de los modelos base, no a este empaquetado.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con el DiT Qwen-Image-2.1-Turbo y muestreo en 4 pasos gracias al adaptador Lightning v2-RL.
- Edición de fotografías (image-editing), apoyada en la torre de visión de Qwen3-VL-8B-Instruct para interpretar la imagen de entrada.
- Comprensión multimodal de la instrucción y de la imagen de referencia mediante Qwen3-VL-8B-Instruct como codificador.
- Ejecución local en NPU Hexagon de Snapdragon 8 Gen 1 y 8+ Gen 1, sin depender de la nube.
- Descarga reanudable y verificación de integridad por sha256 a través de `manifest.json`.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explícito en la información disponible.
- El soporte multilingüe no está declarado en la model card; depende del comportamiento del codificador Qwen3-VL subyacente.

## Casos de uso

- Generación de imágenes offline en móvil: la app HexAnima descarga el paquete una vez y ejecuta el pipeline completo en la NPU, útil para escenarios sin conectividad o con requisitos de privacidad, ya que los prompts y las imágenes no salen del dispositivo.
- Edición fotográfica local en Android: el usuario aporta una foto y una instrucción en lenguaje natural; la torre de visión de Qwen3-VL interpreta la imagen y el DiT aplica la edición, todo en el terminal.
- Prototipado de aplicaciones de imagen generativa para Snapdragon: desarrolladores que quieran evaluar el rendimiento real de un DiT de gran tamaño sobre Hexagon pueden usar el paquete y la app como referencia de integración.
- Investigación sobre cuantización y despliegue en NPU: el esquema v2 (tiles 4-bit sin pérdida para Q4_K y 8-bit para el resto) sirve como caso de estudio de compromiso precisión/memoria en aceleradores móviles.
- Demostraciones y docencia: permite mostrar en un teléfono de gama alta de 2022-2023 un pipeline text-to-image y de edición completo sin infraestructura de servidor.
- Pruebas de experiencia de usuario para apps de creatividad móvil: medir latencia percibida con 4 pasos de muestreo y validar flujos de descarga reanudable de modelos de más de 14 GB.
- No es adecuado para despliegues en servidor ni para integrarse en pipelines estándar de difusión, dado que los pesos solo funcionan con la app HexAnima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: unos 14,3 GB para el paquete completo (codificador de texto 6,2 GB, DiT 6,4 GB, torre de visión 0,9 GB, más embeddings, glue y contextos del VAE).
- SoC objetivo: Qualcomm Snapdragon 8 Gen 1 y 8+ Gen 1, con NPU Hexagon. No se declara compatibilidad con otras plataformas.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño del paquete, se requiere espacio suficiente en almacenamiento y memoria del dispositivo para cargar los componentes por etapas.
- GPU de escritorio: no aplica; los pesos están compilados para Hexagon y no se pueden ejecutar en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no, en el sentido de que no existe backend para ellas; el destino es la NPU móvil.
- Opciones de despliegue: únicamente la aplicación HexAnima (https://github.com/ayanoby/hexanima) con su `manifest.json`. No compatible con vLLM, llama.cpp, Ollama, TGI, diffusers ni ComfyUI.
- Latencia y throughput: no disponibles en la información proporcionada; el uso de 4 pasos de muestreo sugiere una reducción del coste frente al muestreo completo de Qwen-Image-2.1, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| HexAnima Qwen Packs (este) | Paquete de difusion + VLM para NPU Hexagon | no disponible (14,3 GB empaquetados) | no disponible | qwen-research-license (no comercial) | Solo app HexAnima en Snapdragon 8 Gen 1 / 8+ Gen 1 |
| Qwen-Image-2.1-Turbo (original) | DiT text-to-image | no disponible | no disponible | Qwen Research License | Diffusers y ecosistema estandar |
| Qwen3-VL-8B-Instruct (original) | VLM | 8B (nominal) | no disponible | Apache-2.0 | vLLM, TGI, llama.cpp y otros |
| lightx2v/Qwen-Image-Lightning | Adaptador de destilacion (LoRA) | no disponible | no aplica | no disponible | Diffusers / ComfyUI |

La comparativa relevante es frente a los modelos base sin empaquetar: este paquete sacrifica portabilidad y licencia permisiva a cambio de ejecución local en NPU móvil. No se dispone de datos de rendimiento comparado para cuantificar la pérdida de calidad frente al DiT original.

## Limitaciones y advertencias

- Los pesos no son utilizables con otras herramientas: están atados a la app HexAnima y a la NPU Hexagon; no funcionan en diffusers, ComfyUI, llama.cpp ni servidores estándar.
- Licencia Qwen Research License: uso exclusivamente no comercial. Cualquier uso comercial requiere licencia aparte de los titulares correspondientes.
- El proyecto es independiente y no oficial, sin afiliación con Qwen, Unsloth, lightx2v ni Qualcomm, según declara el propio autor.
- Compatibilidad de hardware muy restringida: solo Snapdragon 8 Gen 1 y 8+ Gen 1; no se declaran otros SoC.
- Riesgo de alucinación visual y de fidelidad limitada al prompt en generación de imágenes, inherente a los modelos de difusión; no se documentan evaluaciones de sesgo.
- La cuantización Q5_K_S del DiT y el empaquetado mixto 4/8-bit pueden introducir degradación de calidad frente a los pesos originales en precisión completa; no se aportan métricas.
- Idiomas soportados no declarados: no hay garantía documentada de calidad multilingüe en los prompts.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación comunitaria ni soporte más allá del autor.
- La descarga de 14,3 GB exige almacenamiento y una conexión estables; la app mitiga cortes con reanudación y verificación sha256.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ayanoby/hexanima-qwen-packs
- Aplicación HexAnima: https://github.com/ayanoby/hexanima
- Modelo base de difusión: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Adaptador Lightning: https://huggingface.co/lightx2v/Qwen-Image-Lightning
- Codificador de texto y torre de visión: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia Qwen Research License: incluida como `LICENSE` en el repositorio
- Atribuciones y cambios: `NOTICE.md` en el repositorio
