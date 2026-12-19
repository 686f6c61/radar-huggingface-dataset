# mdaarif-ai/SentinelPatch-Qwen3.5-2B

## Resumen

SentinelPatch-Qwen3.5-2B es un modelo de seguridad de codigo afinado por el usuario mdaarif-ai sobre la base Qwen/Qwen3.5-2B. Se ha entrenado mediante SFT con LoRA (rango 16, 2 epocas) usando la plataforma Adaption AutoScientist para el Adaptive Intelligence Challenge. Su proposito es la deteccion de vulnerabilidades, la explicacion de la causa raiz y la propuesta de parches seguros.

El modelo se orienta a un nicho concreto: identificar patrones CWE comunes (inyeccion SQL CWE-89, XSS CWE-79, credenciales embebidas CWE-798, inyeccion de comandos CWE-78, path traversal CWE-22, IDOR CWE-639) en Python, JavaScript y Java, y devolver refactorizaciones conservadoras y funcionalmente equivalentes. Al partir de un modelo de 2B parametros, el objetivo es un asistente ligero desplegable en entornos con recursos limitados.

Su relevancia radica en la combinacion de tamano reducido, licencia MIT y enfoque defensivo especifico, lo que facilita su integracion en pipelines de revision de codigo, aunque el dataset de entrenamiento es pequeno (600 ejemplos) y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-2B), adaptador LoRA r=16 |
| Parametros totales | 2B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base Qwen3.5 soporta multiples idiomas; el fine-tuning se centra en codigo) |
| Licencia | MIT |
| Formato de pesos | no disponible (adaptador LoRA sobre el modelo base; se espera safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. Sobre el se ha aplicado un adaptador LoRA de rango 16 entrenado durante 2 epocas mediante Supervised Fine-Tuning (SFT) en la plataforma Adaption AutoScientist, dentro del Adaptive Intelligence Challenge.

El dataset de entrenamiento es `code_security_remediation`, con 600 ejemplos estructurados. No se dispone de informacion sobre el numero de tokens totales, la composicion detallada del dataset ni sobre el uso de RLHF o DPO. La innovacion principal es el enfoque especifico en remediacion defensiva de vulnerabilidades sobre un modelo pequeno, no una innovacion arquitectonica.

## Capacidades

- Deteccion de vulnerabilidades en codigo: identifica patrones CWE-89 (SQL Injection), CWE-79 (XSS), CWE-798 (Hardcoded Credentials), CWE-78 (Command Injection), CWE-22 (Path Traversal) y CWE-639 (IDOR).
- Cobertura de lenguajes: Python, JavaScript y Java.
- Explicacion de causa raiz: describe por que un fragmento es vulnerable en lenguaje claro para desarrolladores.
- Refactorizacion segura: propone codigo parcheado conservador y funcionalmente equivalente.
- Generacion de texto y razonamiento sobre codigo (heredados del modelo base).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no documentadas para este fine-tuning).
- Modo de razonamiento (etiquetas think): no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Revision de pull requests en CI/CD: el modelo puede analizar diffs de Python, JavaScript o Java y marcar patrones CWE conocidos antes de fusionar, gracias a su enfoque especifico en vulnerabilidades comunes.
- Analisis estatico asistido en IDE: integrado como asistente local, explica la causa raiz de una vulnerabilidad detectada en tiempo real para el desarrollador.
- Generacion de parches automaticos: propone refactorizaciones conservadoras y funcionalmente equivalentes que el desarrollador puede revisar y aplicar.
- Formacion en seguridad: uso como tutor que explica vulnerabilidades comunes (SQLi, XSS, IDOR) con ejemplos y correcciones en lenguaje claro.
- Auditoria de codigo heredado: escaneo de repositorios con credenciales embebidas (CWE-798) o path traversal (CWE-22) para priorizar remediaciones.
- Despliegue en entornos con recursos limitados: al ser un modelo de 2B, puede ejecutarse en GPU de consumo o incluso CPU cuantizado, lo que permite revision de codigo offline sin enviar codigo a servicios externos.
- Pre-filtrado en pipelines de seguridad: primera pasada rapida que descarta falsos positivos antes de pasar a herramientas SAST mas costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un modelo de 2B en FP16 se estiman aproximadamente 4-5 GB, y en cuantizacion de 4 bits alrededor de 1,5-2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; por tamano, el modelo base de 2B es compatible con GPU de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, segun el tamano del modelo base (2B), aunque no hay confirmacion del autor.
- Opciones de despliegue: no disponibles; al ser un adaptador LoRA sobre Qwen3.5-2B, seria desplegable con frameworks compatibles con el modelo base (vLLM, llama.cpp, Ollama, TGI), pero no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SentinelPatch-Qwen3.5-2B | 2B | no disponible | Seguridad de codigo (CWE) | MIT | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Proposito general | no disponible | Hugging Face |
| Alternativas de seguridad de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento pequeno (600 ejemplos), lo que limita la generalizacion a patrones CWE no cubiertos.
- Cobertura restringida a seis familias CWE y tres lenguajes (Python, JavaScript, Java); otros lenguajes o vulnerabilidades no estan soportados explicitamente.
- Riesgo de alucinacion: al ser un modelo de 2B afinado con pocos datos, puede generar explicaciones o parches incorrectos; requiere revision humana.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones destacadas, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse.
- Caveat de produccion: el modelo se presenta como defensivo; no se documenta proteccion frente a uso dual (por ejemplo, generacion de exploits), lo que debe considerarse en despliegues.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real es desconocido.
- El modelo es un adaptador LoRA: su despliegue requiere cargar el modelo base Qwen3.5-2B junto con el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/mdaarif-ai/SentinelPatch-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GitHub: https://github.com/mdaarif42679-bit/SentinelPatch.git
- Workbench interactivo: https://my-app-mwvcfa.adaptionlabs.app
