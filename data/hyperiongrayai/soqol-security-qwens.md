# HyperionGrayAI/soqol-security-qwens

## Resumen

SOQOL Security Qwens es una colección de adaptadores PEFT LoRA de especialización en seguridad defensiva construidos sobre el modelo base Qwen/Qwen3-8B, desarrollada por HyperionGrayAI dentro de la línea Cybermodels v0.2. El repositorio incluye un adaptador raíz unificado de rango 32, obtenido mediante una fusión SVD thin-QR de ocho especialistas, junto con los ocho adaptadores individuales de rango 16 (y uno de rango 32) que cubren dominios concretos de seguridad: reconocimiento con Nmap NSE, triaje de enrutamiento Linux y CVEs, Q&A de seguridad defensiva, desarrollo de kernel, OWASP WSTG, metodología de pentest, primitivas de vulnerabilidades CWE e internals de Windows.

La propuesta diferencial no es el rendimiento bruto sino el método de entrenamiento: los adaptadores se entrenaron en CPU exclusivamente mediante MeZO nativo (optimización zeroth-order sin gradientes) y pTPU, sin usar GPU. Esto abarata enormemente la especialización sobre un modelo de 8B y permite generar adaptadores pequeños (el repo completo pesa 0,1 GB) que se cargan sobre el base Qwen3-8B con la librería PEFT.

El modelo está pensado para su uso en enjambres de workers paralelos (SOQOL / ClusterFK), donde cada adaptador actúa como un "swarmite" especializado en una tarea acotada. Es relevante para equipos que quieran desplegar asistentes de seguridad defensiva autoalojados sobre hardware modesto, reutilizando el contexto largo y las capacidades multilingües de Qwen3-8B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) con adaptadores LoRA PEFT |
| Parámetros totales | No disponible (adaptadores LoRA; base Qwen3-8B de 8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | No disponible (los adaptadores se cargan en bfloat16 sobre el base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. Sobre él se añaden adaptadores LoRA: el adaptador raíz tiene rango 32 y se construyó mediante una fusión SVD thin-QR exacta de los ocho especialistas, reteniendo el 85,33 % de la energía espectral. Los especialistas individuales son de rango 16, salvo `windows-internals-large-1000`, que es de rango 32. Cada especialista se puede cargar de forma independiente indicando el subfolder correspondiente.

El entrenamiento se realizó exclusivamente en CPU mediante MeZO (optimización zeroth-order que estima gradientes con perturbaciones de la función de pérdida) y pTPU, sin GPUs. Los adaptadores de `lm_head` están diseñados para workers paralelos rápidos en SOQOL / ClusterFK. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; solo se referencia el dataset `HyperionGrayAI/cybermodels-v0.2` como material de entrenamiento y evaluación.

## Capacidades

- Generación de texto especializada en seguridad defensiva sobre el base Qwen3-8B.
- Reconocimiento de red acotado y generación de scripts Nmap NSE (adaptador `soqol-qwen8b-nse-recon`).
- Triaje de enrutamiento y vantage en Linux, y triaje de backports de CVE (`soqol-qwen8b-routing-triage`).
- Preguntas y respuestas de seguridad defensiva basadas en Security StackExchange (`defensive-security-2000`).
- Desarrollo de kernel y drivers Linux (`kernel-dev-335`).
- Defensa de aplicaciones web según OWASP WSTG (`web-app-security-wstg-250`).
- Metodología de evaluación de red y seguridad con alcance definido (`pentest-250`).
- Explicación conceptual de mecánicas de vulnerabilidades y CWE (`vuln-primitives-148`).
- Arquitectura y procesos internos de Windows (`windows-internals-large-1000`).
- Uso como workers especializados en enjambres paralelos (SOQOL / ClusterFK).
- Capacidades heredadas de Qwen3-8B (contexto largo, multilingüismo, tool calling): no verificadas de forma específica en la información disponible.

## Casos de uso

- Triaje automatizado de alertas de seguridad: el adaptador `defensive-security-2000` responde consultas de seguridad defensiva y puede integrarse en un pipeline que enrute alertas a un worker especializado.
- Generación asistida de scripts Nmap NSE: el adaptador `soqol-qwen8b-nse-recon` produce scripts acotados para reconocimiento de red controlado, útil en laboratorios y ejercicios autorizados.
- Revisión de configuraciones de enrutamiento Linux: el adaptador `soqol-qwen8b-routing-triage` ayuda a diagnosticar problemas de vantage y enrutamiento y a priorizar backports de CVE.
- Auditoría de aplicaciones web: el adaptador `web-app-security-wstg-250` guía la aplicación de la metodología OWASP WSTG sobre una aplicación concreta.
- Asistencia en desarrollo de kernel y drivers: el adaptador `kernel-dev-335` responde dudas sobre APIs del kernel Linux y patrones de driver.
- Formación y concienciación: el adaptador `vuln-primitives-148` explica mecánicas de CWE y vulnerabilidades de forma conceptual para equipos junior.
- Enjambre de agentes de seguridad: desplegar varios adaptadores en paralelo como workers de ClusterFK, cada uno resolviendo su dominio y agregando resultados.
- Soporte en entornos Windows: el adaptador `windows-internals-large-1000` responde preguntas sobre procesos y arquitectura interna de Windows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repo de adaptadores ocupa 0,1 GB; el coste real está en cargar el base Qwen3-8B en bfloat16 (aproximadamente 16 GB de VRAM/peso).
- GPU recomendadas para el base: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) permite cargar el base en bf16 con margen ajustado.
- Cuantización del base a 8 o 4 bits (por ejemplo, con bitsandbytes) reduce los requisitos a rangos de 8-12 GB y 5-7 GB respectivamente, aunque la información no detalla combinaciones probadas con los adaptadores.
- Despliegue: PEFT + transformers (según el quick start de la model card); compatible en principio con vLLM y TGI mediante fusión del adaptador, no verificado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOQOL Security Qwens | Qwen3-8B | 8B + LoRA | No disponible | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | — | 8B | No disponible | Apache 2.0 | Hugging Face |
| Qwennifer-Flash (Cybermodels v0.2) | Qwen3-8B | 8B + LoRA fusionado | No disponible | No disponible | Hugging Face |
| Alternativas de seguridad especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Adaptadores de seguridad: pueden producir respuestas plausibles pero incorrectas en dominios de seguridad; requieren validación humana antes de aplicar recomendaciones en producción.
- Riesgo de alucinación heredado de Qwen3-8B, especialmente en detalles de CVEs, versiones de kernel o scripts NSE.
- Entrenamiento en CPU con MeZO: metodología poco común; el rendimiento de los adaptadores no está validado con benchmarks públicos en la información disponible.
- El adaptador raíz retiene el 85,33 % de la energía espectral de los especialistas; puede haber pérdida de matices respecto a cargar cada especialista por separado.
- No se especifican idiomas soportados ni longitud de contexto efectiva de los adaptadores.
- Uso comercial permitido por licencia Apache 2.0, pero el modelo base Qwen3-8B tiene sus propios términos que deben respetarse.
- Orientado a seguridad defensiva; el uso ofensivo no está validado ni respaldado por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HyperionGrayAI/soqol-security-qwens
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento y evaluación: https://huggingface.co/HyperionGrayAI/cybermodels-v0.2
- Adaptador unificado TIES-SVD Qwennifer-Flash: https://huggingface.co/HyperionGrayAI/qwennifer-flash-hax
- Fusión exacta de 14 adaptadores Qwennifer-Flash: https://huggingface.co/HyperionGrayAI/qwennifer-flash-fused
