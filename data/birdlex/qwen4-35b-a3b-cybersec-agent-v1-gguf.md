# Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF

## Resumen

Qwen4-35B-A3B-CyberSec-Agent-v1 es un ajuste fino (fine-tune) especializado en ciberseguridad ofensiva y agentes autónomos de pentesting, desarrollado por el usuario Birdlex sobre el modelo base `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4`, a su vez derivado de `Qwen/Qwen4-35B-A3B`. El modelo conserva la arquitectura MoE del backbone original (35.896 millones de parámetros totales, aproximadamente 3B activos por token) y sus capacidades nativas: contexto de 1 millón de tokens, codificador de visión, cabecera de decodificación especulativa MTP, modo de razonamiento multinivel (off / low / high / xhigh) y soporte multilingüe en ocho idiomas.

El entrenamiento se realizó con LoRA en precisión BF16 y política 100 % on-policy, con el objetivo de corregir modos de fallo típicos de bases MoE sin censura en flujos agénticos: bucles repetitivos de comandos, JSON malformado en llamadas a herramientas, omisión de bloques de razonamiento y exceso de advertencias morales. El resultado es un modelo orientado a reconocimiento, auditoría de código y encadenamiento de exploits en entornos autorizados.

Esta ficha corresponde específicamente al repositorio GGUF, cuantizado en Q4_K_M con tablas PLE separadas en Q8_0 y proyección multimodal BF16, pensado para ejecutarse en una única GPU de 24 GB de VRAM con offload de PLE a RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal, codificador de visión y cabecera MTP de decodificación especulativa |
| Parametros totales | 35.896.231.808 (≈35,9B) |
| Parametros activos | ≈3B (denominación A3B) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | GGUF Q4_K_M (backbone), PLE Q8_0, mmproj BF16; la familia incluye además NVFP4, MLX 4-bit (4,841 bpw) y Strata |
| Idiomas soportados | en, zh, ja, ko, de, fr, es y multilingüe |
| Licencia | dealignai-community-v0.3 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp); repositorios hermanos en NVFP4, MLX y Strata |
| Tamano del repositorio | 44,7 GB (backbone 22 GB + PLE 22 GB + visión 903 MB) |
| Modalidades | Texto e imagen (pipeline image-text-to-text) |
| Modos de razonamiento | off / low / high / xhigh (etiquetas think) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 expertos enrutados de 256 unidades, atención lineal, conexiones hiper-conexión y una cabecera MTP (multi-token prediction) para decodificación especulativa. Conserva íntegro el codificador de visión, el router, las tablas PLE de aproximadamente 38 GB y todos los expertos enrutados congelados durante el ajuste.

El fine-tune se aplicó con LoRA en BF16 puro y política 100 % on-policy, restringido únicamente a las capas de atención y de experto compartido (250 módulos densos). El desplazamiento relativo medio de pesos en `self_attn.o_proj` fue de 0,0084 %, lo que explica que las capacidades generales del modelo base se preserven casi intactas. El entrenamiento se centró en cuatro ejes: estabilidad de tool calling multi-turno y retención de la cadena de razonamiento, pentesting autónomo con encadenamiento de exploits multi-paso, reducción de autocensura en las trazas de razonamiento y preservación de capacidades generales mediante entrenamiento on-policy.

## Capacidades

- Generación de texto, razonamiento multinivel (off / low / high / xhigh) y matemáticas.
- Tool calling y function calling con esquemas JSON; el ajuste refuerza la convergencia tras errores de herramienta y la autocorrección.
- Razonamiento agéntico multi-paso: reconocimiento black-box, auditoría white-box de código y rutas, verificación de PoC con scripts y encadenamiento de exploits entre endpoints.
- Cobertura de superficies de ataque: autenticación/autorización, clases de inyección, fallos criptográficos y de protocolo, SSRF/XXE y superficies de ataque de IA/MCP.
- Capacidades multimodales de imagen y texto (codificador de visión incluido en el repo como mmproj BF16).
- Multilingüe en inglés, chino, japonés, coreano, alemán, francés y español.
- Decodificación especulativa mediante cabecera MTP y compatibilidad con DFlash2.
- Modo sin censura: reduce advertencias y rechazos implícitos en flujos de seguridad autorizados.

## Casos de uso

- Pentesting autónomo de caja negra: el modelo ejecuta reconocimiento, enumeración de servicios y verificación de PoC encadenando llamadas a herramientas, con 1M de contexto para mantener el estado de la sesión completa sin truncar el historial de comandos.
- Auditoría white-box de código y rutas: tras exponer una fuga de `.git`, el modelo analiza el código fuente y las rutas de la aplicación para localizar vulnerabilidades y proponer exploits verificables, gracias a su entrenamiento específico en este escenario.
- Agente de red-team en pipelines de CI/CD: integrado vía tool calling, puede ejecutar análisis estáticos y dinámicos de seguridad sobre cada build, emitiendo informes estructurados en JSON con los campos de esquema requeridos.
- Análisis de documentos y capturas con visión: el codificador de visión permite interpretar diagramas de red, capturas de interfaz o respuestas HTTP para extraer información relevante en tareas de reconocimiento.
- Automatización de respuesta a incidentes: el contexto de 1M tokens permite cargar logs extensos y trazas de eventos para correlacionar indicadores y generar hipótesis de compromiso.
- Formación y laboratorios de seguridad: en entornos controlados, el modelo puede guiar ejercicios de explotación y explicar el razonamiento técnico paso a paso sin las advertencias excesivas que lastran a bases censuradas.
- Orquestación de agentes MCP: el ajuste cubre superficies de ataque de IA/MCP, por lo que es adecuado para auditar servidores de herramientas y flujos agénticos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento medido que aparece en la model card es de inferencia: 73,5 tok/s en DGX Spark GB10 con CUDA y offload de PLE a CPU, y 67–87 tok/s con MTP en Strata Engine sobre el mismo hardware.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 22 GB de backbone + 22 GB de PLE + 903 MB de visión; con el PLE descargado a RAM del sistema, el backbone Q4_K_M cabe en una GPU de 24 GB.
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 (24 GB) con 32 GB o más de RAM del sistema; DGX Spark GB10 (128 GB UMA) como referencia medida.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con offload de PLE; no cabe completo en VRAM en tarjetas de 16 GB o menos.
- Opciones de despliegue: llama.cpp y LM Studio para este repo GGUF; los repositorios hermanos cubren SGLang (NVFP4, contexto 1M), mlx-lm (MLX 4-bit en Apple Silicon, pico de carga medido 36,4 GB) y Strata Engine (`.strata v1.2`, GPUs de 24–32 GB NVIDIA / AMD / Intel y AMD Strix Halo).
- Latencia y throughput: 73,5 tok/s medidos en DGX Spark GB10 con offload de PLE; 67–87 tok/s con MTP en Strata Engine. No hay datos de latencia para el resto de configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CyberSec-Agent-v1 (GGUF) | 35,9B totales / ≈3B activos | 1M | GGUF Q4_K_M, llama.cpp / LM Studio | dealignai-community-v0.3 | Ajuste específico de ciberseguridad agéntica |
| Qwen4-35B-A3B-CyberSec-Agent-v1 (NVFP4) | 35,9B totales / ≈3B activos | 1M | NVFP4, 48 GB, SGLang | dealignai-community-v0.3 | Variante para servidores y Blackwell |
| Qwen4-35B-A3B-CyberSec-Agent-v1 (MLX-4bit) | 35,9B totales / ≈3B activos | 1M | MLX 4,841 bpw, 34 GB | dealignai-community-v0.3 | Variante para Apple Silicon |
| Qwen4-35B-A3B-CyberSec-Agent-v1 (Strata) | 35,9B totales / ≈3B activos | 1M | `.strata v1.2`, 24,87–28,08 GB | dealignai-community-v0.3 | Variante para Strata Engine |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35,9B totales / ≈3B activos | 1M | NVFP4 | no disponible | Modelo base sin ajuste de ciberseguridad |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico frente a modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un ajuste sin censura orientado a seguridad ofensiva, es previsible una menor adherencia a rechazos de seguridad genéricos.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; el modelo puede generar comandos o exploits plausibles pero incorrectos, por lo que toda salida debe validarse en entornos controlados.
- Limitaciones de contexto e idioma: el contexto de 1M tokens está verificado en la familia, pero el rendimiento efectivo en ventanas muy largas no está medido en este repo; los idiomas declarados son ocho, sin datos de calidad por idioma.
- Restricciones de licencia: la licencia `dealignai-community-v0.3` es de tipo "other" y no se han detallado sus términos en la información disponible; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- Caveat de producción: el uso del modelo para pruebas de penetración exige autorización explícita del sistema objetivo; el ajuste reduce deliberadamente las advertencias y rechazos, lo que traslada al operador toda la responsabilidad sobre el uso legítimo.
- El despliegue en GPU de 24 GB requiere offload de las tablas PLE a RAM del sistema, lo que introduce dependencia de la memoria del host y de su ancho de banda.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF
- Repositorio NVFP4: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4
- Repositorio MLX-4bit: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit
- Repositorio Strata: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-Strata
- Modelo base: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Motor Strata: https://github.com/Niko1221/Strata
