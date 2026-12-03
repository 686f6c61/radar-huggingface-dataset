# callensxavier/jepa-seclm-v1

## Resumen

JEPA-SecLM v1 es un ajuste fino (LoRA proyectado en el espacio nulo ortogonal) del modelo Qwen2.5-Coder-7B-Instruct, desarrollado por callensxavier, orientado a la deteccion y parcheo de vulnerabilidades CVE en codigo C y Python. El modelo combina dos especialistas: un revisor/embedder que clasifica pares de parcheo CVE con una precision reportada del 95,0% (AUROC 0,9375) y un parcheador conciso entrenado con GRPO sobre senales de AddressSanitizer y UndefinedBehaviorSanitizer, que duplica el Pass@8 en pruebas reales de 25,0% a 50,0% respecto al modelo base.

La propuesta tecnica central es el uso de `ThinProjectedLoRALinear`, que restringe todas las actualizaciones LoRA al nucleo ortogonal ker(V_0) de las direcciones de prosa de referencia (Delta W = B A P_0). Segun el autor, esto evita el olvido catastrofico de capacidades generales: el drift medido en WikiText y LAMBADA es practicamente nulo (-0,00011 y -0,00076). El autor afirma haber verificado formalmente 24 teoremas en Lean 4 (sin `sorry`) para respaldar la invariancia algebraica de las direcciones de referencia y la composicion lineal de especialistas de dominio.

El modelo se publica bajo licencia AGPL-3.0, con un repositorio de solo 0,1 GB (pesos del adaptador, no del modelo completo) y sin descargas ni likes en el momento de la consulta. Es relevante para investigadores interesados en tecnicas de ajuste fino con garantias de no interferencia entre especialistas y en aplicaciones de seguridad ofensiva/defensiva asistida por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA proyectados en espacio nulo ortogonal (`ThinProjectedLoRALinear`) |
| Parametros totales | 7,62B (modelo base) + adaptadores LoRA proyectados (tamano exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-7B-Instruct; valor exacto no confirmado) |
| Tipos de cuantizacion | NF4 (mencionado en el titulo del modelo); GGUF incluido como artefacto de release |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | Adaptadores LoRA proyectados + artefacto GGUF + `release_manifest.json` con verificacion SHA-256 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct y aplica un ajuste fino con LoRA cuya matriz de actualizacion se proyecta sobre el espacio nulo ortogonal de un conjunto de direcciones de referencia V_0: Delta W = B A P_0, donde P_0 = I - V_0^T V_0. El autor reporta que la norma de Frobenius ||B A V_0^T||_F se mantiene por debajo de 10^-5, lo que garantiza que las direcciones de prosa de referencia permanecen algebraicamente invariantes. El entrenamiento se realizo en una NVIDIA Tesla T4 local con al menos 4.300 MiB de VRAM libre, y el autor menciona GPUs voluntarias de HiveMind.

El pipeline de entrenamiento combina DPO sobre el dataset CyberNative/Code_Vulnerability_Security_DPO y GRPO con senales de ASan/UBSan sobre datasets de vulnerabilidades (DetectVul/devign, bstee615/bigvul, PrimeVul/CVEfixes). El autor distingue dos etapas: un revisor verboso entrenado con DPO y un parcheador conciso entrenado con GRPO (Stage 1B P_0-ASan-GRPO), y afirma que el principio de desacoplamiento modular ker(V_0) permite que ambos especialistas coexistan sin interferencia. La verificacion formal se realizo en Lean 4 (`lean4/JepaLeanMMLeCunSpec.lean`, teoremas T1-T24, 0 `sorry`). No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Clasificacion y revision de pares de parcheo CVE (revisor/embedder con 95,0% de precision reportada y AUROC 0,9375).
- Generacion de parches de codigo concisos para vulnerabilidades en C y Python, validados con `gcc -fsanitize=address,undefined` y PoC en Python.
- Razonamiento sobre seguridad: deteccion de CWEs, analisis de informes de pentesting y auditorias de repositorios (se reporta `firewall_ok=True` y `risk=0` en auditorias reales).
- Capacidades heredadas de Qwen2.5-Coder-7B-Instruct: generacion de codigo, razonamiento y matematicas (no re-medidas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (heredado del base, no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidad especial: preservacion de capacidades generales mediante proyeccion en espacio nulo (drift casi nulo en WikiText y LAMBADA).

## Casos de uso

- Auditoria automatizada de repositorios: el revisor CVE puede clasificar pares de parcheo y detectar vulnerabilidades en pull requests; el autor reporta auditorias reales sobre `HiveMind` y `xPersonaShield` con resultados verificados.
- Generacion de parches de seguridad en C: el parcheador conciso produce correcciones validadas con ASan/UBSan, adecuado para pipelines de CI/CD que ejecutan sanitizers como oraculo de verificacion.
- Deteccion de CWEs en codigo Python: el modelo se entrena con PoC en Python y puede generar pruebas de concepto para validar vulnerabilidades detectadas.
- Analisis de informes de pentesting: segun la model card, el modelo procesa informes (`firewall_pentest_report.json`) y emite un veredicto de seguridad.
- Investigacion en ajuste fino sin olvido: el modelo sirve como referencia reproducible para estudiar tecnicas de proyeccion en espacio nulo y composicion de especialistas via HiveMind Swarm Federated Fusion.
- Educacion y formacion en seguridad: el modelo puede explicar y clasificar vulnerabilidades CVE con contexto de parcheo, util para entrenamiento de equipos de seguridad.
- Integracion en pipelines DevSecOps: el adaptador GGUF permite despliegue en entornos con recursos limitados (entrenado en T4), con embedder compatible en CPU sin VRAM.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| CVE DPO 200 Acc / AUROC | 95,0% / 0,9375 |
| RankMe / Verb R@5 / Sym R@5 | 96,0 / 100,0% / 99,2% |
| Heldout ASan PoC Pass@8 (parcheador) | 50,0% (2,00x base 25,0%) |
| Heldout ASan Greedy@1 / SelfJEPA@1 | 25,0% / 12,5% (base 12,5% / 0,0%) |
| Drift WikiTest / LAMBADA | -0,00011 / -0,00076 |
| Max P0 Intrusion (||BAV_0^T||) | 5,51e-07 |
| Oracle verifier HiveMind (16 C-ASan + PoC Python) | 16/16 verificado; Pass@8 = 50,0% |
| Auditoria `xPersonaShield` | scanned=6, passed=True, risk=0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 7,62B en NF4 requiere aproximadamente 4-6 GB, y el autor confirma entrenamiento en una Tesla T4 con al menos 4.300 MiB libres.
- GPU recomendadas: NVIDIA Tesla T4 (validada por el autor); para el modelo base de 7B en precision completa se recomendarian A100/H100, pero no se confirma en la informacion.
- Cabe en GPU consumer: si, segun el autor (T4); se espera compatible con RTX 3060/4060 en cuantizacion NF4 o GGUF, aunque no se confirma explicitamente.
- Opciones de despliegue: llama.cpp / Ollama (artefacto GGUF incluido); vLLM y TGI no confirmados; embedder compatible en CPU sin VRAM en el puerto `:8096`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-SecLM v1 | 7,62B + LoRA | no disponible | Seguridad CVE + parcheo ASan | AGPL-3.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct (base) | 7,62B | no disponible en esta ficha | Codigo general | Apache-2.0 (segun el base) | Amplia |
| Alternativas especializadas en seguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de seguridad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se publica con 0 descargas y 0 likes; no hay validacion independiente de los resultados reportados por el autor.
- Los benchmarks son autoinformados y no han sido reproducidos por terceros; los numeros de Pass@8 y AUROC deben tratarse con cautela.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios de red requiere publicar el codigo fuente derivado.
- El modelo esta especializado en C y Python; su rendimiento en otros lenguajes no esta documentado.
- Riesgo de alucinacion en la generacion de parches: un parche incorrecto puede introducir nuevas vulnerabilidades o romper funcionalidad; se recomienda validacion con sanitizers y revision humana.
- La afirmacion de verificacion formal en Lean 4 (24 teoremas, 0 `sorry`) no ha sido auditada de forma independiente en la informacion disponible.
- El repositorio es de solo 0,1 GB, lo que sugiere que contiene adaptadores y artefactos, no los pesos completos del modelo base; es necesario descargar Qwen2.5-Coder-7B-Instruct por separado.
- No se documentan sesgos conocidos ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- El contexto maximo no se especifica; para casos de uso con codigo extenso conviene verificar el limite real antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-seclm-v1
- Repositorio GitHub: https://github.com/xaviercallens/HiveMind
- Dataset de benchmark: https://huggingface.co/datasets/callensxavier/jepa-seclm-benchmark-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset DPO: https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO
- Dataset Devign: https://huggingface.co/datasets/DetectVul/devign
- Dataset BigVul: https://huggingface.co/datasets/bstee615/bigvul
- Dataset CVEfixes: https://huggingface.co/datasets/PrimeVul/CVEfixes
