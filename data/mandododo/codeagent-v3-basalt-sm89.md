# mandododo/CodeAgent-v3-Basalt-sm89

## Resumen

CodeAgent-v3-Basalt-sm89 es un paquete listo para ejecutar del modelo Private-AI-US/Qwen4-35B-A3B-Abliterated-CodeAgent-v3-GSQ-RCO-GGUF, publicado por mandododo. Incluye el pack de pesos en formato Basalt (.basalt v2) y una compilación de Windows del motor de inferencia Basalt orientada a GPUs Ada Consumer (sm_89, RTX 40-series). El modelo subyacente es un Qwen4-35B-A3B: un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos, orientado a generación de código y agentes.

La relevancia de este repositorio es de empaquetado e ingeniería de despliegue, no de entrenamiento nuevo: permite poner en marcha un MoE de 35B en una GPU de 16 GB (RTX 4080) gracias a la cuantización IQ3_XXS de los expertos, manteniendo el drafter MTP y la tabla n-gram en BF16, y ofrece un endpoint compatible con la API de OpenAI en `http://127.0.0.1:8080/v1` con nombre de modelo `codeagent-v3`. El repo ocupa 60,6 GB (62 GB tras la instalación; se requieren ~72 GB libres en un NVMe) y la licencia declarada es Apache-2.0.

El autor reporta unos 288 tok/s para una petición en una RTX 4090 con 64 GB de RAM, y 273 tok/s manteniendo 8 GB de VRAM reservados para simular una tarjeta de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B); formato de artefacto Basalt v2 |
| Parametros totales | 35B (según nomenclatura Qwen4-35B-A3B) |
| Parametros activos | 3B (nomenclatura Qwen4-35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos IQ3_XXS (GSQ-RCO); tabla n-gram en BF16; pack referenciado como BF16-MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (motor Basalt: MIT) |
| Formato de pesos | `.basalt` (versión 2), repartido en 8 partes de 8 GiB; modelo base en GGUF |

## Arquitectura y entrenamiento

El artefacto empaqueta un modelo MoE de la familia Qwen4, con variante 35B-A3B (35B totales, 3B activos por token). El pack `.basalt` contiene los expertos cuantizados en GSQ-RCO IQ3_XXS, la tabla n-gram en BF16 procedente del GGUF original, el drafter MTP (copiado de un pack base Qwen4-35B-A3B mediante `--sections-from`, lo que habilita decodificación especulativa/multi-token prediction) y el codificador de visión, lo que implica capacidades multimodales de imagen. El modelo base derivado se describe como "abliterated", es decir, con las direcciones de rechazo eliminadas.

No se publican en la información disponible datos de entrenamiento, número de tokens, composición del dataset ni detalles de RLHF/DPO. Tampoco se detallan hiperparámetros de la arquitectura del motor Basalt. El repo es un repackaging: aporta el binario `basalt-v0.7.3-ada-home-sm89-windows-x64.zip`, las DLL de cuBLAS 13.4.3, un script PowerShell de instalación con verificación SHA-256, instrucciones y una configuración por defecto para 16 GB de VRAM.

## Capacidades

- Generación de texto y código con foco en tareas de agente (CodeAgent v3).
- Razonamiento multi-paso y soporte de agentes, según la nomenclatura del modelo base.
- Capacidad multimodal de imagen: el pack incluye el image encoder y Basalt expone un endpoint compatible con OpenAI, por lo que admite entradas de imagen si el servidor las enruta.
- Decodificación especulativa vía drafter MTP incluido en el pack.
- Integración con OpenCode y T3 Code mediante el proveedor OpenCode que el script configura.
- Endpoint local compatible con la API OpenAI (`/v1`, modelo `codeagent-v3`).
- El modelo base está abliterated: no presenta los rechazos habituales de seguridad.

## Casos de uso

- Agente de programación en local: el modelo se sirve en `http://127.0.0.1:8080/v1` y OpenCode lo consume como proveedor, permitiendo ciclos editar/evaluar código en una estación con RTX 40-series y sin conexión a APIs externas.
- Autocompletado y edición asistida en IDE: con 273-288 tok/s en una 4090 y un MoE de solo 3B activos, la latencia por token es baja y permite un loop interactivo sobre archivos de código.
- Reproducción de entornos off-line: el script de instalación verifica SHA-256 y empaqueta motor, DLL y modelo en un directorio único, lo que encaja en entornos con red restringida o auditoría de la toolchain.
- Análisis de capturas o documentos de código (OCR/comprensión de imagen): el imagen encoder incluido permite pasar imágenes al endpoint compatible, útil para explicar diagramas o leer fragmentos de pantalla.
- Prototipado de workflows de agentes con T3 Code: el script instala OpenCode y lo enruta al modelo, de modo que un equipo puede validar un agente multi-paso con un modelo de 35B sin salir de la máquina.
- Evaluación de cuantización en hardware cliente: la configuración de 16 GB (con 8 GB reservados) sirve para medir calidad y velocidad de la IQ3_XXS antes de decidir el despliegue en una 4080 real.
- Base para fine-tuning o ablations sobre Qwen4-35B-A3B: el modelo base en GGUF y el drafter MTP son utilizables en pipelines de investigación, aunque convertirlos a otros formatos requiere trabajo adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las cifras del autor sobre inferencia:

| Escenario | VRAM | RAM | Tokens/s | Notas |
|---|---|---|---|---|
| RTX 4090 (sm_89) | 24 GB | 64 GB | ~288 | Una petición |
| RTX 4090 con 8 GB reservados | 16 GB efectivos | 64 GB | ~273 | Simula tarjeta de 16 GB |

No se han probado estos valores en una RTX 4080 real ni con 16 GB de RAM del sistema.

## Requisitos de hardware

- VRAM: el pack está configurado por defecto para tarjetas de 16 GB; el autor lo validó en una RTX 4090 de 24 GB reservando 8 GB de VRAM para simular una 4080.
- GPU recomendadas: RTX 40-series (sm_89) con driver NVIDIA R580 o superior. No se ha probado en RTX 30-series, RTX 50-series ni AMD/CPU.
- Cabe en consumer GPU: sí, en tarjetas de 16 GB de la familia RTX 40; no se indica soporte para inferencia por CPU ni GPU de menos de 16 GB.
- Disco: NVMe con ~72 GB libres para la instalación (62 GB quedan ocupados); el repo pesa 60,6 GB en partes de 8 GiB.
- RAM del sistema: 64 GB probados; 16 GB no está verificado.
- Software y despliegue: Windows 10/11 x64 con PowerShell, motor Basalt 0.7.3 (fork `ada-home` de github.com/armandodollia/basalt_ada, construcción `KurrynDev13/Basalt-Ada 0.7.3`), cuBLAS 13.4.3, OpenCode y T3 Code como clientes; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~288 tok/s (24 GB) y ~273 tok/s (16 GB simulados), una petición.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| CodeAgent-v3-Basalt-sm89 (este) | 35B / 3B | No disponible | `.basalt` v2 | Apache-2.0 | ~288 tok/s en RTX 4090 (autor) |
| Private-AI-US/Qwen4-35B-A3B-Abliterated-CodeAgent-v3-GSQ-RCO-GGUF | 35B / 3B | No disponible | GGUF (GSQ-RCO) | Apache-2.0 | No disponible |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | safetensors | No disponible | No disponible |

No hay datos de benchmarks ni de contexto en la información disponible para los tres modelos, por lo que la comparación se limita a parametrización, formato y licencia.

## Limitaciones y advertencias

- El modelo base está abliterated: no aplica los rechazos de seguridad habituales, con lo que puede producir contenido que otros modelos censuran. No es adecuado para servicios expuestos a usuarios finales sin filtros propios.
- Riesgo de alucinación sin cuantificar: no se publican benchmarks de código ni de razonamiento, y la IQ3_XXS en los expertos puede degradar calidad frente a una mayor precisión sin medición oficial.
- Incompatibilidad de formato: los pesos solo se distribuyen en `.basalt` v2; no hay GGUF equivalentes en este repo, y el modelo base en GGUF es un artefacto distinto.
- Restricciones de despliegue: el binario `sm89` está compilado solo para sm_89 en Windows x64. Sin recompilar desde el fork, no es ejecutable en otros SO o arquitecturas.
- El script de instalación requiere un directorio nuevo o vacío y modifica el entorno (instala Python, OpenCode y una configuración para 16 GB); conviene revisarlo antes de ejecutarlo en sistemas compartidos.
- No se han verificado 16 GB de RAM del sistema ni una RTX 4080 real; el consumo de memoria fuera de VRAM puede causar fallos o swap.
- Idioma y contexto: no se declaran idiomas soportados ni longitud de contexto; no se puede asumir un idioma concreto ni una ventana larga sin pruebas.
- Licencias: el modelo es Apache-2.0, pero las DLL de cuBLAS 13.4.3 son redistribuibles de NVIDIA y el motor Basalt es MIT; hay que cumplir las tres. Los archivos de instrucciones no indican una política de reutilización distinta, aunque la documentación recomienda citar créditos a Private-AI-US y a KurrynDev13.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mandododo/CodeAgent-v3-Basalt-sm89
- Modelo base GGUF: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-CodeAgent-v3-GSQ-RCO-GGUF
- Modelo Qwen original (según créditos): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork del motor Basalt Ada: https://github.com/armandodollia/basalt_ada (rama `ada-home`)
- Origen Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
