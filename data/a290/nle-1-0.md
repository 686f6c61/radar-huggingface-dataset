# a290/NLE-1.0

## Resumen

NLE 1.0 es un modelo de lenguaje de 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) especializado en ingeniería de redes, desarrollado por el usuario a290. Se trata de un ajuste fino mediante QLoRA sobre Qwen3.5-9B, orientado a la escritura de configuraciones Cisco IOS-XE, la construcción de topologías de laboratorio en Cisco Modeling Labs (CML), la lectura de salidas de comandos show y la resolución de fallos de red a partir de la evidencia disponible. El modelo resuelve el problema de la baja fiabilidad de los modelos generalistas en tareas de configuración de equipos de red, donde un error sintáctico o de parámetros puede dejar un dispositivo inoperativo.

La propuesta diferencial es la verificación empírica del corpus de entrenamiento: cada configuración y cada respuesta de troubleshooting fue validada en un laboratorio real, arrancando el equipo, inyectando el fallo, aplicando la respuesta y confirmando la corrección mediante las comprobaciones del propio laboratorio. Las respuestas que no funcionaron fueron descartadas. Esto produce un modelo con un rendimiento muy superior al de su base en tareas de configuración (100 frente a 46,7 en el benchmark de laboratorio) y en construcción completa de laboratorios (100 frente a 0), a costa de una ligera degradación en conocimiento general (TruthfulQA cae 5 puntos).

El modelo se distribuye en formato GGUF cuantizado (Q4_K_M y Q8_0), safetensors en bf16 fusionados y el adaptador LoRA aislado. Está pensado para ejecutarse con llama.cpp, Ollama, LM Studio o vLLM, con la recomendación de desactivar el modo de razonamiento (thinking off) y temperatura 0. Su licencia es Apache-2.0, igual que la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B), ajuste fino QLoRA |
| Parámetros totales | 9.409.813.744 (aproximadamente 9,4 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración recomendada en llama.cpp y Ollama) |
| Tipos de cuantización | GGUF Q4_K_M (5,7 GB) y Q8_0 (9,5 GB); bf16 en safetensors (18,8 GB); adaptador LoRA (350 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionado), GGUF (Q4_K_M y Q8_0), adaptador LoRA |
| Modelo base | Qwen/Qwen3.5-9B |
| Dataset de ajuste | allenai/tulu-3-sft-mixture (replay) más datos propios de redes |
| Tamaño del repositorio | 34,4 GB |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only de aproximadamente 9,4 mil millones de parámetros. El ajuste se realizó mediante QLoRA con rango 32, alpha 32, aplicado a todas las capas lineales, con tasa de aprendizaje 8e-5 y programación coseno, una época, secuencias empaquetadas a 6.144 tokens y cálculo de pérdida únicamente sobre las respuestas. El adaptador resultante se fusionó con los pesos base para producir los safetensors en bf16; el codificador visual del modelo base se conserva sin cambios en esos pesos, aunque los GGUF son solo texto.

El corpus de entrenamiento combina cinco porciones: automatización de laboratorio (2.700 filas, con 1.545 archivos YAML de CML, 857 scripts Python virl2 ejecutados contra un mock offline de la API y 298 ejemplos de la colección comunitaria de CML); lectura de salidas de comandos show (1.333 filas construidas a partir de datos de prueba del parser ntc-templates para IOS, IOS-XE, NX-OS, ASA y otros); configuración (750 escenarios generados, cada uno aplicado en laboratorio real y conservado solo si las comprobaciones pasaban); troubleshooting (677 fallos inyectados en laboratorios reales, con correcciones conservadas solo si el laboratorio confirmaba la reparación); y replay general (1.541 filas: 879 respuestas del propio Qwen3.5-9B a prompts de Tulu-3 más 662 ejemplos de Tulu-3). La innovación técnica principal no es arquitectónica sino metodológica: el filtrado del dataset por verificación en laboratorio real, que elimina respuestas plausibles pero incorrectas.

## Capacidades

- Generación de configuraciones Cisco IOS-XE completas y correctas, verificadas en laboratorio real.
- Construcción de topologías de laboratorio en Cisco Modeling Labs (CML), incluyendo archivos YAML y scripts Python virl2.
- Lectura e interpretación de salidas de comandos show de IOS, IOS-XE, NX-OS, ASA y otros sistemas.
- Troubleshooting de fallos de red a partir de la evidencia disponible en las salidas de comandos.
- Conocimiento de protocolos de enrutamiento y conmutación: OSPF (single y multi-area), EIGRP, eBGP, iBGP sobre OSPF, enrutamiento estático, trunks VLAN, LACP EtherChannel y HSRP.
- Generación de texto conversacional y respuesta a preguntas de conocimiento general (heredado del modelo base).
- Capacidad de visión heredada del codificador visual del modelo base en los pesos safetensors (no disponible en los GGUF).
- Modo de razonamiento (thinking) funcional pero no evaluado; se recomienda desactivarlo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- **Generación de configuraciones IOS-XE en producción**: el modelo escribe configuraciones completas para escenarios de enrutamiento y conmutación (OSPF, EIGRP, BGP, VLANs, EtherChannel, HSRP) que han sido validadas en laboratorio. Se usaría como asistente para generar borradores de configuración que un ingeniero revisa antes de aplicar, reduciendo el tiempo de escritura manual y los errores sintácticos.

- **Diagnóstico de fallos de red a partir de salidas show**: dado un conjunto de salidas de comandos show (interfaces, tablas de rutas, vecinos, logs), el modelo identifica la causa probable del fallo y propone la corrección. Es adecuado porque fue entrenado con fallos inyectados en laboratorio y correcciones verificadas, y en tipos de fallo no vistos en entrenamiento resolvió el 80% (16 de 20) frente al 55% (11 de 20) del modelo base.

- **Construcción automatizada de laboratorios CML**: el modelo genera archivos YAML de topología y scripts virl2 para desplegar laboratorios de práctica. Aunque es su área más débil (43,3% de acierto en automatización), resulta útil para generar esqueletos de laboratorio que el usuario ajusta, y alcanzó el 100% en construcciones completas de laboratorio del benchmark.

- **Formación y certificación de ingenieros de red**: el modelo puede actuar como tutor que propone escenarios de laboratorio, explica configuraciones y guía la resolución de fallos. Su conocimiento de protocolos (84% en el benchmark de conocimiento de protocolos, igual que el base) y su capacidad de generar topologías lo hacen adecuado para entornos de práctica.

- **Asistente de operaciones de red en turnos de guardia**: integrado en un chatbot interno, el modelo puede interpretar salidas de comandos pegadas por el operador y sugerir pasos de diagnóstico. La ventana de contexto de 16.384 tokens permite incluir varias salidas show en una sola consulta.

- **Automatización de documentación de red**: el modelo puede transformar salidas de comandos show en documentación estructurada (inventario de interfaces, tablas de vecinos, resúmenes de configuración), aprovechando su entrenamiento en lectura de salidas de IOS, IOS-XE, NX-OS y ASA.

- **Generación de scripts de verificación post-cambio**: tras aplicar un cambio de configuración, el modelo puede proponer los comandos show y las comprobaciones necesarias para validar que el cambio surtió efecto, basándose en su experiencia con verificaciones de laboratorio.

## Benchmarks y rendimiento

Benchmark de laboratorio de red (200 tareas, corrección automática; configuración y troubleshooting se aplican a dispositivos IOS-XE reales y solo pasan si las comprobaciones del laboratorio pasan):

| Categoría | Tareas | Qwen3.5-9B | NLE 1.0 |
|---|---:|---:|---:|
| Puntuación ponderada | 200 | 44,5 | 78,5 |
| Configuración (verificada en vivo) | 60 | 46,7 | 100 |
| Conocimiento de protocolos | 50 | 84 | 84 |
| Troubleshooting (verificado en vivo) | 50 | 38 | 64 |
| Automatización de laboratorio (YAML CML, scripts virl2) | 30 | 0 | 43,3 |
| Construcción completa de laboratorio | 10 | 0 | 100 |

En tipos de fallo no vistos en entrenamiento, NLE 1.0 resolvió el 80% (16 de 20) frente al 55% (11 de 20) del modelo base.

Benchmarks generales (EleutherAI lm-evaluation-harness, ambos modelos en 4-bit NF4 con cómputo bf16; ± un error estándar; IFEval y TruthfulQA son conjuntos completos, el resto son muestras de 300 ítems, 200 para GSM8K y 20 por materia para MMLU):

| Benchmark | Qwen3.5-9B | NLE 1.0 | Cambio |
|---|---:|---:|---:|
| MMLU (5-shot, muestreado) | 66,6 ± 1,4 | 66,5 ± 1,4 | −0,1 |
| ARC-Challenge (25-shot, muestreado) | 64,7 ± 2,8 | 65,0 ± 2,8 | +0,3 |
| HellaSwag (10-shot, muestreado) | 70,0 ± 2,7 | 70,0 ± 2,7 | 0,0 |
| WinoGrande (5-shot, muestreado) | 74,7 ± 2,5 | 75,3 ± 2,5 | +0,6 |
| GSM8K (5-shot, muestreado) | 83,5 ± 2,6 | 86,0 ± 2,5 | +2,5 |
| IFEval (prompt, strict; 541 completo) | 82,8 ± 1,6 | 80,4 ± 1,7 | −2,4 |
| TruthfulQA MC2 (817 completo) | 52,3 ± 1,5 | 47,3 ± 1,5 | −5,0 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: Q4_K_M requiere aproximadamente 5,7 GB de pesos más overhead de contexto; Q8_0 requiere aproximadamente 9,5 GB; bf16 requiere aproximadamente 18,8 GB.
- **GPU recomendadas**: para Q4_K_M, una RTX 3060 de 12 GB o superior es suficiente; para Q8_0, una RTX 4070 Ti de 16 GB o superior; para bf16, una A100 de 40 GB, H100 o RTX 4090 de 24 GB (esta última con margen justo).
- **Cabe en GPU de consumo**: sí, en Q4_K_M y Q8_0 en GPUs de 12-16 GB. En bf16 requiere GPU profesional o de gama alta con 24 GB o más.
- **Opciones de despliegue**: llama.cpp (llama-server con `--jinja -c 16384 --temp 0 --chat-template-kwargs '{"enable_thinking": false}'`), Ollama (Modelfile con temperatura 0 y num_ctx 16384), LM Studio, vLLM (con safetensors bf16), Transformers.
- **Latencia y throughput estimados**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en redes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLE 1.0 | 9,4 mil millones | 16.384 | 78,5 (benchmark propio de 200 tareas) | Apache-2.0 | Hugging Face (GGUF, safetensors, LoRA) |
| Qwen3.5-9B (base) | 9,4 mil millones | no disponible | 44,5 (mismo benchmark) | Apache-2.0 | Hugging Face |
| Modelos generalistas de 7-9B (p. ej. Llama 3.1 8B, Mistral 7B) | 7-8 mil millones | 8.192-32.768 | no disponible (no evaluados en el benchmark de NLE) | licencias variables | Hugging Face |

La comparación directa solo está disponible frente al modelo base, que es el único evaluado con el mismo benchmark de laboratorio. No se han publicado resultados de otros modelos especializados en redes en la información disponible.

## Limitaciones y advertencias

- **Sesgo hacia IOS-XE**: el entrenamiento de configuración y troubleshooting se realizó íntegramente en dispositivos IOS-XE; NX-OS e IOS-XR aparecen principalmente en los datos de lectura de salidas show, por lo que su rendimiento en configuración de estas plataformas es previsiblemente inferior.
- **Automatización de laboratorio débil**: los archivos YAML de CML y los scripts Python virl2 pasan menos de la mitad de las veces (43,3% en el benchmark), lo que limita su uso autónomo en esta área.
- **Mayor propensión a misconceptions**: TruthfulQA MC2 cae 5,0 puntos respecto al modelo base (de 52,3 a 47,3), lo que indica que NLE 1.0 elige con más frecuencia una idea errónea común frente a la respuesta verdadera en preguntas de conocimiento general (salud, folclore, historia). Dos intentos de recuperar esta métrica (menor intensidad del adaptador y más datos de replay general) no dieron resultado o costaron demasiada habilidad de red.
- **Riesgo de alucinación con confianza**: el propio autor advierte que el modelo puede equivocarse con seguridad. Las configuraciones deben revisarse antes de aplicarlas a equipos en producción y probarse primero en laboratorio.
- **Modo thinking no evaluado**: el modelo fue entrenado y probado con el razonamiento desactivado; el modo thinking funciona pero no se evaluó su calidad.
- **Idioma**: solo inglés. No hay soporte declarado de castellano ni de otros idiomas.
- **Licencia**: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y recomienda revisión humana de las configuraciones.
- **Contexto limitado a 16.384 tokens**: suficiente para varias salidas show, pero insuficiente para volcados de configuración muy extensos o logs de gran tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a290/NLE-1.0
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Colección comunitaria de CML: https://github.com/CiscoDevNet/cml-community
- Dataset de replay Tulu-3: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Página del proyecto (mencionada en la model card, sin URL explícita): no disponible
- Paper, blog o demo adicionales: no disponible en la información proporcionada
