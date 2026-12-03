# keio-csg/tsumiki-27b-lora

## Resumen

TSUMIKI-27B es un adaptador LoRA sobre el modelo denso Qwen/Qwen3.8-27B, desarrollado por el grupo de investigacion Keio-CSG (Keio University, Computer Science Group) para la generacion automatica de layouts de circuitos integrados analogicos. El adaptador esta especializado en el flujo de diseno SkyWater SKY130 de 1,8 V, un PDK abierto, y su proposito es producir descripciones de layout que superen las comprobaciones industriales de DRC (Magic) y LVS (Netgen), ademas de la simulacion post-layout con RC-PEX mediante ngspice.

El modelo aborda un problema concreto del sector EDA: la escasez de modelos de lenguaje abiertos capaces de razonar sobre topologias analogicas y restricciones fisicas de layout sin depender de datos propietarios de foundry. Para ello, el autor entrena exclusivamente con circuitos SKY130 construidos internamente y verificados con herramientas abiertas, evitando cualquier PDK comercial o salida de modelos cerrados.

La relevancia actual reside en su enfoque de entrenamiento: 12k trayectorias SFT sin truncamiento, un SFT adicional de "thinking" restringido a reparacion local y 10 iteraciones de GRPO con recompensa basada en verificadores (Magic/Netgen). El adaptador tiene rango LoRA 32 y alpha 64, con un peso de repositorio de 0,6 GB, lo que lo hace desplegable sobre el modelo base de 27B en configuraciones de dos GPU de consumo mediante vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3.8-27B |
| Parametros totales | 27B (modelo base); adaptador LoRA de rango 32 (tamano de repo 0,6 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun el ejemplo de despliegue con `--max-model-len 16384`); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros. La contribucion del autor es un LoRA con rango 32, alpha 64 y dropout 0,05, entrenado en tres fases: (1) SFT sobre 12.000 trayectorias de circuitos SKY130 1,8 V sin truncamiento de secuencia; (2) un SFT adicional de "thinking" restringido a reparacion local, orientado a que el modelo razone solo sobre correcciones puntuales de layout; y (3) 10 iteraciones de GRPO con recompensa basada en verificadores reales (Magic DRC, Netgen LVS y ngspice para post-layout).

La innovacion principal es el uso de verificadores EDA abiertos como funcion de recompensa en RL, lo que permite optimizar directamente la tasa de exito en DRC/LVS en lugar de una proxy de perdida de lenguaje. El entrenamiento es "clean-room": solo topologias SKY130 construidas internamente, sin datos de PDK propietario ni salidas de modelos cerrados. El paper asociado es arXiv:2612.03056.

## Capacidades

- Generacion de descripciones de layout analogico/mixed-signal para el PDK SkyWater SKY130 1,8 V.
- Razonamiento sobre restricciones de diseno: cumplimiento DRC (Magic) y LVS (Netgen).
- Reparacion local de layouts: modo "thinking" entrenado especificamente para corregir errores puntuales.
- Generacion de codigo y texto en el dominio EDA (tags `code-generation`, `text-generation`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al bucle de reparacion local descrito.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de razonamiento restringido a reparacion; evaluacion post-layout con RC-PEX y ngspice.

## Casos de uso

- Generacion de layouts de bloques analogicos basicos: el modelo produce descripciones de layout para circuitos de un solo bloque (track Easy, 108 circuitos no vistos) con una tasa best-of-4 del 93,5 %, adecuado para prototipado rapido en SKY130.
- Sintesis de macros multi-bloque: en el track Medium (36 macros primarios) alcanza el 100 % best-of-4, util para generar macros compuestos que deben pasar DRC y LVS antes de integrarse en un chip.
- Reparacion automatica de layouts con errores DRC/LVS: el SFT de "thinking" de reparacion local permite introducir un layout fallido y obtener correcciones puntuales, reduciendo el ciclo manual de depuracion en Magic.
- Verificacion post-layout asistida: el track RC-PEX (20 circuitos, ngspice) con 90 % best-of-4 permite usar el modelo para proponer ajustes que sobrevivan a la extraccion parásita.
- Diseno jerarquico de subsistemas: en Hard-16 (subsistemas de 58-110 dispositivos) logra 75 % FULL, util para descomponer y ensamblar subsistemas complejos.
- Investigacion en EDA y LLMs: el benchmark SKY130 separado por familias y el verificador GDS-only del repositorio permiten reproducir resultados y estudiar recompensas basadas en verificadores.
- Formacion y docencia en diseno analogico: al ser Apache-2.0 y funcionar sobre PDK abierto, sirve para entornos academicos sin acceso a PDK comerciales.

## Benchmarks y rendimiento

Resultados publicados en la model card (pista SKY130 con Magic DRC + Netgen LVS, sin solapamiento de familias):

| Track | First-shot | Single-run (5r) | Best-of-4 (5r) |
|---|---:|---:|---:|
| Easy (108 circuitos, 39 familias) | 40,0 % | 70,8 % | 93,5 % (101/108) |
| Medium (36 macros, 15 familias) | 43,1 % | 76,4 % | 100,0 % (36/36; 45/45 full) |
| RC-PEX post-layout (20 circuitos, ngspice) | 30,0 % | 66,2 % | 90,0 % (18/20) |
| Pooled leaf blocks (164 tareas) | — | — | 94,5 % (155/164) |
| Hard-16 jerarquico (16 subsistemas 58-110 disp.) | — | — | 75,0 % FULL (12/16); 13/16 DRC+LVS |
| Frozen-assembler unseen 6 (subsistemas 70-90 disp.) | — | — | 100,0 % FULL (6/6; 27/27 hojas) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,6 GB; el modelo base de 27B en BF16 requiere aproximadamente 54 GB de pesos, por lo que en la practica se necesitan al menos 2 GPU con 24-40 GB cada una o cuantizacion del base.
- GPU recomendadas: el quickstart oficial usa `--tensor-parallel-size 2` en "2 consumer GPUs"; para produccion se recomiendan A100 40/80 GB, H100 o L40S.
- Cabe en consumer GPU: si, segun el autor, con dos GPU de consumo (por ejemplo 2x RTX 4090 de 24 GB) usando vLLM con tensor parallelism; con cuantizacion del base podria reducirse a una sola GPU de 24 GB, aunque no se documenta en la informacion disponible.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32`; llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSUMIKI-27B (este) | 27B (LoRA r=32) | 16.384 tokens (despliegue) | Layout analogico SKY130 | Apache-2.0 | Hugging Face + GitHub |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Proposito general | no disponible | Hugging Face |
| Alternativas EDA abiertas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables especializados en layout analogico con PDK abierto en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente para SKY130 1,8 V; no cubre PDK comerciales (planar o FinFET) ni otros nodos.
- Rendimiento no perfecto: en Hard-16 jerarquico solo alcanza 75 % FULL best-of-4; el first-shot en Easy es 40,0 %, lo que exige multiples muestras y verificacion.
- Riesgo de alucinacion en descripciones de layout: toda salida debe validarse con Magic DRC, Netgen LVS y, cuando aplique, RC-PEX con ngspice.
- Idiomas soportados no documentados; el uso esta orientado a prompts tecnicos en el dominio EDA.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar Qwen/Qwen3.8-27B y respetar su licencia y limitaciones.
- Las trayectorias de entrenamiento no se redistribuyen; solo se publican el API v1.0, el verificador GDS-only y los benchmarks.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre correccion fisica de los layouts generados.
- No hay datos publicados de sesgos, toxicidad ni evaluaciones generales del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/keio-csg/tsumiki-27b-lora
- Paper (arXiv): https://arxiv.org/abs/2612.03056
- Project page: https://keio-csg.github.io/tsumiki/
- Codigo, API v1.0, verificador y benchmark: https://github.com/Keio-CSG/tsumiki
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
