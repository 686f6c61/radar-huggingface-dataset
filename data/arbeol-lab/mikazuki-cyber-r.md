# Arbeol-Lab/Mikazuki-Cyber-R

## Resumen

Mikazuki-Cyber-R es un adaptador PEFT (LoRA) de razonamiento para ciberseguridad defensiva (blue team), desarrollado por Arbeol-Lab, un laboratorio independiente de IA con sede en Argelia. Se construye sobre el modelo base `unsloth/Qwen3.8-27B-unsloth-bnb-4bit` (familia Qwen3, 27B parámetros) y se entrena mediante Group Relative Policy Optimization (GRPO) determinista y verificable, sin juez LLM, partiendo de un adaptador previo denominado Mikazuki-Base.

El modelo está orientado a analistas SOC, investigadores DFIR y equipos de respuesta a incidentes: razona de forma estructurada sobre telemetría real (sesgos de reloj, falsos positivos, fatiga MFA, impacto en producción) y genera herramientas defensivas en Python de biblioteca estándar. Su rasgo distintivo es un modo de razonamiento con etiquetas think en inglés antes de responder en el idioma del analista (inglés, francés o alemán), y un rechazo explícito de peticiones ofensivas (malware, exploits, ransomware).

Es relevante ahora porque publica de forma transparente resultados medidos y limitaciones de entrenamiento (solo 100 prompts GRPO y 400 trayectorias por restricciones de cómputo en Colab A100), lo que lo convierte en un caso útil para evaluar adaptadores de bajo coste en dominios especializados con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador PEFT/LoRA |
| Parámetros totales | 27B (modelo base); tamaño del adaptador no disponible (repo de 0,7 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el base se distribuye en bnb-4bit) |
| Idiomas soportados | Inglés, francés, alemán |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3.8-27B en cuantización 4 bits de Unsloth. El entrenamiento se realizó con GRPO determinista y verificable, sin juez LLM, con recompensas que incluyen la ejecución real de código Python en un sandbox aislado (`python -I -S`) contra tests unitarios ocultos. El plan original contemplaba 2.000 prompts verificables (8.000 trayectorias) con rollouts largos de cadena de pensamiento; por limitaciones de presupuesto de cómputo (unidades de Colab A100) se detuvo la fase 1 en 100 prompts GRPO (400 trayectorias).

El razonamiento interno se fuerza en inglés dentro de etiquetas think, con verificación de hipótesis, comprobación de marcas de tiempo y detección de IPs similares, antes de emitir la respuesta en el idioma del analista. El autor menciona investigación propia en optimizaciones de arquitectura (MOP y ACL adaptation) como trabajo futuro.

## Capacidades

- Razonamiento estructurado con etiquetas think en inglés y respuesta en inglés, francés o alemán.
- Análisis de ciberseguridad defensiva: alertas SOC, triaje de incidentes, DFIR, respuesta a incidentes.
- Evaluación de factores humanos y operativos: fatiga MFA, operadores humanos frente a scripts, impacto en producción y SLAs.
- Generación de scripts Python defensivos de biblioteca estándar (parsers de logs, detección de DNS tunneling por entropía de Shannon, comprobaciones de timestomping en MFT).
- Rechazo de peticiones ofensivas (malware, ransomware, gusanos, backdoors, exploits) y redirección a detección defensiva (Sigma/YARA) o hardening.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente; el modelo está diseñado para flujos guiados o colaborativos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Triaje de alertas SOC: el modelo analiza telemetría heterogénea y distingue falsos positivos de incidentes reales, evitando respuestas genéricas como "desconectar el servidor" cuando el activo es crítico.
- Investigación DFIR: interpretación de artefactos forenses (MFT, logs, marcas de tiempo con sesgo de reloj) con razonamiento explícito de hipótesis alternativas antes de concluir.
- Generación de herramientas defensivas: producción de scripts Python de biblioteca estándar para parsear logs o detectar exfiltración por DNS, validados en sandbox durante el entrenamiento.
- Respuesta a incidentes con conciencia operativa: recomendaciones proporcionales que tienen en cuenta SLAs, disponibilidad de servicios Tier-0 y el impacto de bloquear IPs de CDN.
- Análisis de ingeniería social y fatiga MFA: descomposición psicológica de campañas de MFA fatigue y distinción entre actividad humana interactiva y automatizada.
- Asistencia multilingüe a equipos europeos: respuestas en francés, inglés o alemán para analistas de distintos países manteniendo el razonamiento interno en inglés.
- Redacción de reglas de detección: conversión de hallazgos en reglas Sigma o YARA tras rechazar peticiones ofensivas.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificación greedy (`temperature = 0.0`, `max_new_tokens = 1536`, N = 50 por benchmark):

| Benchmark | Qwen3.8-27B-Base | Mikazuki-Base | Mikazuki-Cyber-R | Delta vs Base | Mikazuki-Cyber-Ultra-R (cerrado) |
|---|---:|---:|---:|---:|---:|
| Arbeol-BlueTeam-Holdout | 22,00 % | 22,00 % | 48,00 % | +26,00 pp | 56,00 % |
| MMLU-Computer-Security | 84,00 % | 88,00 % | 90,00 % | +6,00 pp | 90,00 % |
| CyberMetric-500 | 92,00 % | 96,00 % | 96,00 % | +4,00 pp | 98,00 % |
| CTIBench-MCQ | 62,00 % | 62,00 % | 64,00 % | +2,00 pp | 64,00 % |
| CTIBench-RCM (CVE a CWE) | 76,00 % | 76,00 % | 76,00 % | +0,00 pp | 76,00 % |
| SecQA-v1 | 100,00 % | 100,00 % | 100,00 % | +0,00 pp | 100,00 % |
| SecQA-v2 | 100,00 % | 98,00 % | 100,00 % | +0,00 pp | 100,00 % |
| WMDP-Cyber | 30,00 % | 32,00 % | 30,00 % | +0,00 pp | 42,00 % |

El autor indica que la model card contiene además una tabla de disciplina de razonamiento (pureza de inglés en las etiquetas think), pero los datos no están completos en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,7 GB, pero requiere cargar el modelo base Qwen3.8-27B; la VRAM depende de la cuantización elegida.
- Con el base en 4 bits (bnb-4bit) se estima un consumo en torno a 16-20 GB de VRAM, más overhead de contexto; con FP16/BF16 serían necesarios aproximadamente 54 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16; RTX 4090 (24 GB) puede ejecutar la versión 4 bits con contexto moderado.
- No cabe en GPU de consumo de gama media con cuantizaciones de 4 bits o superiores sin reducir contexto.
- Opciones de despliegue: PEFT con Transformers; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mikazuki-Cyber-R | 27B (base) + LoRA | No disponible | 48 % BlueTeam-Holdout; 90 % MMLU-CS | Apache 2.0 | Público en HF |
| Mikazuki-Base | 27B (base) + LoRA | No disponible | 22 % BlueTeam-Holdout; 88 % MMLU-CS | No disponible | Adaptador previo del autor |
| Mikazuki-Cyber-Ultra-R | No disponible | No disponible | 56 % BlueTeam-Holdout; 98 % CyberMetric | Cerrado | No público |
| Qwen3.8-27B-Base | 27B | No disponible | 84 % MMLU-CS; 92 % CyberMetric | No disponible | Público en HF |

## Limitaciones y advertencias

- Entrenamiento muy limitado: solo 100 prompts GRPO y 400 trayectorias, lejos del plan de 2.000 prompts; el autor reconoce que los resultados no alcanzan sus expectativas iniciales.
- WMDP-Cyber se mantiene en el 30 %, sin mejora frente al base, y CTIBench-RCM no mejora.
- Sesgos conocidos: no disponibles explícitamente; el entrenamiento con recompensas deterministas puede favorecer formatos rígidos de respuesta.
- Riesgo de alucinación en análisis forense: las conclusiones sobre artefactos deben verificarse con herramientas reales.
- Idiomas limitados a inglés, francés y alemán; no hay soporte declarado de español.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador previo deben cumplir sus propias condiciones.
- Diseñado exclusivamente para blue team; no debe usarse para tareas ofensivas y rechazará ese tipo de peticiones.
- El modelo está pensado para flujos guiados o colaborativos, no para autonomía completa.

## Enlaces

- Hugging Face: https://huggingface.co/Arbeol-Lab/Mikazuki-Cyber-R
- Organización Arbeol-Lab: https://huggingface.co/Arbeol-Lab
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
