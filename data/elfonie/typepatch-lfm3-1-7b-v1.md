# Elfonie/typepatch-lfm3-1.7b-v1

## Resumen

TypePatch 1.7B es un modelo especializado desarrollado por Elfonie para la recuperación de tipos en ingeniería inversa de binarios. Parte del modelo base LiquidAI/LFM3-1.7B y se ha afinado específicamente para predecir estructuras C, punteros y firmas de funciones a partir de la salida descompilada de Ghidra. El modelo se distribuye en formato GGUF cuantizado (Q4_K_M de 1,16 GiB y Q8_0 de 1,98 GiB) y está pensado para ejecutarse localmente con llama.cpp, eliminando la necesidad de llamadas a API en la nube durante la recuperación de tipos.

El modelo resuelve un problema concreto del análisis de malware y la ingeniería inversa: la reconstrucción manual de tipos en código descompilado es lenta y propensa a errores. TypePatch automatiza esta tarea generando esquemas JSON estructurados que se pueden aplicar directamente en Ghidra o consultar a través de un servidor MCP desde agentes de programación. Con 1.990.945.600 parámetros de pesos completos y un tamaño de descarga de 1,16 GiB en su cuantización por defecto, es lo bastante pequeño para ejecutarse en GPU de consumo.

Su relevancia actual radica en la combinación de un modelo compacto con un flujo de trabajo completo (plugin de Ghidra, servidor MCP, esquemas JSON restringidos) que permite a agentes de IA locales realizar análisis de seguridad sin enviar código propietario o muestras de malware a servicios externos. El autor ha publicado una versión v2.0 que amplía el soporte a arquitecturas MIPS32, PowerPC32, RISC-V y ARM Thumb-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.990.945.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (1,16 GiB), Q8_0 (1,98 GiB); calibracion imatrix |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un modelo de 1.7B parámetros. El autor no detalla la arquitectura interna del modelo base en la información disponible, pero el pipeline de entrenamiento sí está documentado: se partió de pares de funciones descompiladas con información de tipos recuperada de símbolos de depuración, se realizó un ajuste supervisado de parámetros completos (full-parameter SFT) y posteriormente un entrenamiento con refuerzo mediante GRPO. El checkpoint publicado corresponde al paso 160 de GRPO.

La innovación técnica principal no está en la arquitectura del modelo sino en el flujo de inferencia restringida: el cliente construye un esquema JSON por función que constriñe la salida del modelo, y el modelo recibe como entrada la arquitectura, la convención de llamada, el código descompilado, los accesos a memoria observados y las llamadas cercanas. La salida es un parche estructurado con campos como offset, tamaño, tipo y puntero. El modelo se acompaña de un archivo de calibración (typepatch_v1_calibration.json) y hashes SHA-256 para verificación de integridad.

## Capacidades

- Predicción de estructuras C, punteros y firmas de funciones a partir de código descompilado de Ghidra.
- Generación de salida estructurada en JSON restringida por esquema (structured output).
- Integración con agentes de programación mediante servidor MCP (Model Context Protocol).
- Flujo de trabajo con plugin de Ghidra 12.2 y JDK 25 para aplicar los parches de tipos directamente en el descompilador.
- Capacidad conversacional (etiqueta `conversational` en los metadatos del Hub).
- Ejecución local sin llamadas a API en la nube para la recuperación de tipos.
- Soporte de cuantización con imatrix para reducir el tamaño manteniendo la calidad.
- La versión v2.0 añade soporte para MIPS32, PowerPC32, RISC-V y ARM Thumb-2 (según la model card).

## Casos de uso

- Análisis de malware en entorno aislado: el modelo permite recuperar tipos de funciones en binarios sospechosos sin enviar muestras a servicios en la nube, lo que es crítico cuando el binario no puede salir del entorno de análisis. La ejecución local con llama.cpp y el servidor MCP facilitan la integración en estaciones de análisis air-gapped.
- Ingeniería inversa de software propietario: un analista puede aplicar los parches de tipos generados por el modelo en Ghidra para acelerar la comprensión de estructuras de datos en binarios sin símbolos de depuración, reduciendo el tiempo dedicado a renombrar campos manualmente.
- Automatización de pipelines de análisis de seguridad: el servidor MCP expone el modelo a agentes de programación que pueden consultar los tipos recuperados sin necesidad de abrir Ghidra, integrándose en flujos de triaje automatizado de binarios.
- Auditoría de vulnerabilidades en código compilado: al recuperar firmas de funciones y estructuras, el modelo ayuda a identificar accesos a memoria con offsets concretos que pueden señalar errores de límites o corrupción de memoria.
- Formación y documentación de reversing: el modelo puede explicar la relación entre accesos a memoria y campos de estructura (por ejemplo, dos funciones que actualizan el mismo float y sugieren campos `health` y `max_health`), lo que resulta útil como apoyo didáctico.
- Comparación de cuantizaciones en producción: el autor documenta que Q4_K_M y Q8_0 obtienen resultados casi idénticos (90,1 % de F1 en offset de bytes, 58,2 % vs 57,0 % en F1 de punteros), lo que permite elegir la descarga de 1,16 GiB para uso diario y reservar Q8_0 para validación.
- Análisis de firmware embebido (con la versión v2.0): el soporte añadido para MIPS32, PowerPC32, RISC-V y ARM Thumb-2 permite aplicar el flujo a binarios de routers, dispositivos IoT y sistemas embebidos.

## Benchmarks y rendimiento

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| F1 en offset de bytes (433 funciones) | 90,1 % | 90,1 % |
| F1 de punteros | 58,2 % | 57,0 % |

| Prueba | TypePatch local (Intel Arc B580) | Mistral Large 4 (red) |
|---|---|---|
| 15 funciones TinyXML2 (inferencia + stitching) | 13,09 s | 138,06 s |

Los tiempos excluyen Ghidra y el chat del agente. Según la model card, Mistral Large 4 dejó menos accesos a punteros sin procesar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GiB para Q4_K_M y 2 GiB para Q8_0, más el overhead de contexto de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 2-4 GiB de VRAM; el autor reporta pruebas en Intel Arc B580.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GiB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp (llama-server), servidor MCP incluido en el paquete `typepatch`, plugin de Ghidra 12.2 con JDK 25, Python 3.12+.
- Latencia y throughput: 13,09 s para 15 funciones en Intel Arc B580 (inferencia local + stitching), frente a 138,06 s con Mistral Large 4 por red.
- Almacenamiento: 3,4 GB de tamaño de repositorio; la descarga por defecto es de 1,16 GiB (Q4_K_M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TypePatch 1.7B (Elfonie) | 1.990.945.600 | no disponible | Recuperacion de tipos en Ghidra, salida JSON restringida | lfm1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible | Modelo base generalista | lfm1.0 | Hugging Face |
| Mistral Large 4 | no disponible | no disponible | Modelo generalista en la nube | no disponible | API hospedada |

La comparativa con Mistral Large 4 es la única documentada por el autor en términos de tiempo de ejecución (13,09 s local frente a 138,06 s en red para 15 funciones). No se dispone de comparativas con otros modelos especializados en ingeniería inversa en la información proporcionada.

## Limitaciones y advertencias

- La licencia lfm1.0 es una licencia "other" con términos específicos; es necesario revisar el enlace de licencia antes de usar el modelo en producción comercial.
- El modelo está especializado en recuperación de tipos a partir de salida de Ghidra; su rendimiento fuera de ese dominio (chat general, código, matemáticas) no está documentado y probablemente sea limitado.
- La F1 de punteros es moderada (57-58 %), lo que indica que la identificación de punteros sigue siendo un punto débil.
- El modelo predice nombres de campos basados en su ubicación (por ejemplo, `field_0x34`); el propósito semántico del campo debe inferirse del código.
- Los tiempos reportados excluyen Ghidra y el chat del agente, por lo que la latencia real en un flujo completo será mayor.
- Si se usa un agente hospedado, el proveedor puede recibir las respuestas de las herramientas, lo que compromete el aislamiento local.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto en la documentación disponible.
- La versión v1 no soporta MIPS32, PowerPC32, RISC-V ni ARM Thumb-2; para esos casos hay que usar la v2.0.
- El modelo requiere un esquema JSON construido por el cliente para funcionar correctamente; un prompt de chat genérico omite ese contexto y degrada la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1
- Versión v2.0: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del proyecto: https://github.com/Elfonie/TypePatchLLM
- Guía para agentes: https://github.com/Elfonie/TypePatchLLM/blob/main/AGENT_GUIDE.md
- Resultados de benchmarks: https://github.com/Elfonie/TypePatchLLM/blob/main/benchmarks/RESULTS.md
- Referencia de herramientas: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1/blob/main/tools/SKILL.md
- Vídeo de demostración: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1/resolve/main/assets/typepatch_demo.mp4
- Archivo de calibración: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1/resolve/main/typepatch_v1_calibration.json
- Hashes SHA-256: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1/resolve/main/sha256.json
- Plugin, wheel e instrucciones: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1/blob/main/tools/README.md
- Ejemplo de función de entrada: https://github.com/Elfonie/TypePatchLLM/blob/main/examples/extracted_game_entity.json
- Esquema de prompt y salida: https://github.com/Elfonie/TypePatchLLM/blob/main/serving/schema.py
- Preparación de datos: https://github.com/Elfonie/TypePatchLLM/tree/main/data_factory
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
