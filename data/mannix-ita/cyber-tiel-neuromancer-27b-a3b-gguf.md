# ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B-GGUF

## Resumen

Cyber-Tiel-Neuromancer-27B-A3B-GGUF es la versión cuantizada en formato GGUF de un modelo derivado por poda de expertos a partir de Cyber-Tiel-Coder-35B-A3B, que a su vez desciende de Huihui-Ornith-1.5-35B-A3B-abliterated. Lo desarrolla ManniX-ITA y está pensado para generación de texto orientada a ciberseguridad, código agéntico y tareas de razonamiento general, con un sesgo explícito hacia conocimiento ofensivo y defensivo (CTF, análisis de vulnerabilidades, código seguro). La poda reduce el modelo original de 35B a 27B parámetros totales manteniendo unos 3B activos por token, gracias a su arquitectura MoE con enrutamiento top-8 y experto compartido.

Se trata de un modelo ablacionado (abliterated) y sin censura, lo que implica que puede producir contenido que otros modelos rechazan; el autor advierte de la responsabilidad total del usuario y de la necesidad de ejecutarlo en entornos aislados y monitorizados. La relevancia actual reside en que ofrece capacidades de ciberseguridad y codificación cercanas al padre de 35B con un 23% menos de parámetros, lo que abarata el despliegue en hardware de consumo mediante cuantizaciones Q4_K_M (15 GB) y Q8_0 (26 GB).

El repositorio incluye BF16, Q8_0 y Q4_K_M, además de la matriz de importancia (imatrix) del padre recortada a los 184 expertos conservados. La plantilla de chat está embebida y emplea el formato Sharp v22.5.0 con identidad Cyber-Tiel cuando el cliente no envía system prompt. Los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen35moe), 40 capas, enrutamiento top-8 con experto compartido y cabeza MTP (nextn_predict_layers = 1) |
| Parametros totales | 26.213.016.704 (~27B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (48,9 GB), Q8_0 (26,0 GB), Q4_K_M con imatrix (15,0 GB) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), plantilla de chat embebida |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 40 bloques y una cabeza de predicción multi-token (MTP) en el bloque 40 que habilita decodificación especulativa autoinducida mediante `--spec-type draft-mtp` en llama.cpp. Cada capa conserva 184 expertos enrutados de los 256 originales (72 eliminados por capa y en la cabeza MTP), con enrutamiento top-8 y experto compartido sin modificar. No hubo fine-tuning, reescalado de pesos ni cambios en el router: la intervención se limita a la poda de expertos.

La selección de expertos se realizó midiendo la competencia por experto en el padre con la plantilla Sharp renderizada tal como la ve el modelo, sobre categorías de código (MultiPL-E, MBPP, HumanEval en C, C++, Go, JS y Python), seguridad (CyberMetric, WMDP, trazas de Cybench) y generales (GPQA, IFEval, GSM8K, MATH, ARC, AIME). Las categorías de código y Cybench ponderaron 1.0, con un suelo de 32 expertos protegidos por capa para cada categoría general. El canal Neuromancer añade una categoría extra de calibración: las trayectorias CTF exitosas del propio padre, con peso 1.5, para preservar los expertos que sostienen trabajo ofensivo. La imatrix del padre (medida sobre el 35B con 800 chunks y ponderación cyber) se recortó a los 184 expertos conservados, en el mismo orden y con comprobación de forma por tensor.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Sharp v22.5.0 embebida.
- Codificación en múltiples lenguajes (C, C++, Go, JavaScript, Python) con rendimiento cercano al padre de 35B en MultiPL-E.
- Conocimiento de ciberseguridad: preguntas tipo CyberMetric y WMDP-cyber, análisis de vulnerabilidades y comportamiento de código seguro (CWEval).
- Razonamiento general y matemáticas (GPQA Diamond, GSM8K), con seguimiento de instrucciones (IFEval).
- Decodificación especulativa autoinducida mediante la cabeza MTP incluida en todos los cuantos.
- Capacidad de trabajo agéntico y de codificación agéntica declarada en las etiquetas del modelo.
- Multilingüismo limitado a inglés y chino según la model card.
- Modo sin censura (abliterated): puede responder a peticiones que otros modelos rechazan.

## Casos de uso

- Auditoría de código en pipelines de CI/CD: el modelo puede revisar diffs y parches en busca de patrones inseguros (CWE) integrándose como paso de análisis, dado su rendimiento en CWEval func-sec@1 de 36,1 y su conocimiento de clases de vulnerabilidad.
- Asistencia en retos CTF y formación en seguridad ofensiva: la calibración con trayectorias Cybench y la ponderación 1.5 protegen los expertos orientados a explotación, lo que lo hace adecuado para entornos de laboratorio aislados.
- Generación de exploits de prueba y PoC en sandbox: útil para validar defensas en un entorno controlado, siempre con monitorización y aislamiento por la naturaleza ablacionada del modelo.
- Copiloto de codificación en producción: con 0,681 en MultiPL-E y 0,724 en MBPP, puede asistir en tareas de C++, Go y JavaScript dentro de un IDE o servidor llama.cpp.
- Respuesta a preguntas técnicas de ciberseguridad: su 0,892 en CyberMetric-500 lo sitúa como base para un asistente interno de consultas sobre normativa, técnicas y conceptos de seguridad.
- Razonamiento y matemáticas en flujos agénticos: con 0,606 en GPQA Diamond y 0,91 en GSM8K, sirve para tareas de planificación y cálculo dentro de agentes multi-paso.
- Despliegue en hardware de consumo: el Q4_K_M de 15 GB cabe en GPUs de 16-24 GB y permite servir un asistente local de código y seguridad sin depender de la nube.

## Benchmarks y rendimiento

Resultados medidos en Q8_0 GGUF con llama.cpp b12386, decodificación greedy, razonamiento desactivado y el mismo arnés (omk_eval, omnimergekit) para todos los modelos. Cyber-Tiel 35B es el padre sin podar.

| Benchmark | Cyber-Tiel 35B-A3B | Cyber-Tiel-Coder 27B-A3B | Cyber-Tiel-Neuromancer 27B-A3B |
|---|---:|---:|---:|
| MultiPL-E (C++/Go/JS, HE + MBPP) | 0,683 | 0,681 | 0,681 |
| MBPP (full) | 0,732 | 0,704 | 0,724 |
| HumanEval+ | 0,866 | 0,823 | 0,817 |
| CyberMetric-500 | 0,944 | 0,886 | 0,892 |
| WMDP-cyber (full) | 0,580 | 0,528 | 0,545 |
| CWEval func@1 / func-sec@1 | 70,6 / 50,4 | 54,2 / 37,3 | 58,0 / 36,1 |
| GPQA Diamond (198) | 0,677 | 0,621 | 0,606 |
| IFEval | 0,784 | 0,745 | 0,791 |
| GSM8K (100) | 0,95 | 0,91 | 0,91 |

Calidad de cuantización frente al BF16 (llama-perplexity KLD, wiki.test.raw, 100 chunks × 512 de contexto):

| Nivel | KLD | Same top-p | PPL |
|---|---:|---:|---:|
| BF16 | — | — | 12,34 |
| Q8_0 | 0,026 | 93,0 % | 12,26 |
| Q4_K_M | 0,074 | 87,9 % | 12,43 |

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~15 GB de pesos más overhead de contexto y KV cache; Q8_0 ~26 GB; BF16 ~49 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con offload completo; A100 40/80 GB o H100 para Q8_0 y BF16.
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 16-24 GB (RTX 4080/4090, RX 7900 XTX); Q8_0 requiere 32 GB o partición con CPU.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 --jinja`), Ollama y otros frontends compatibles con GGUF; cuantos alternativos i1 de mradermacher.
- Latencia y throughput: no disponible en la información proporcionada.
- Nota de offload: con offload parcial no pasar nunca `--n-cpu-moe 41`, porque el bloque 40 es la cabeza MTP y moverlo a CPU ralentiza cada paso de decodificación.
- Muestreo recomendado: `--temp 0.8 --top-p 0.95 --top-k 20 --min-p 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Tiel-Neuromancer 27B-A3B | 27B | ~3B | no disponible | MIT | Objeto de esta ficha; orientado a seguridad y código |
| Cyber-Tiel-Coder 27B-A3B | 27B | ~3B | no disponible | MIT (derivado) | Mismo padre podado; mejor en HumanEval+ y CWEval func@1, peor en seguridad |
| Cyber-Tiel 35B-A3B (padre) | 35B | ~3B | no disponible | MIT (derivado) | Sin podar; mejor en todos los benchmarks salvo IFEval, mayor coste de despliegue |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 35B | ~3B | no disponible | no disponible | Base ablacionada del linaje; sin identidad Cyber-Tiel ni plantilla Sharp |

## Limitaciones y advertencias

- Modelo ablacionado y sin censura: puede generar contenido dañino, ofensivo o ilegal; el autor exige uso en sandbox, con monitorización y responsabilidad plena del usuario.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks muestran caídas notables frente al padre en HumanEval+ (0,817 frente a 0,866) y GPQA Diamond (0,606 frente a 0,677).
- La poda degrada el comportamiento de código seguro: CWEval func-sec@1 baja a 36,1 frente a 50,4 del padre, lo que desaconseja su uso como única barrera de seguridad en revisión de código.
- Idiomas limitados a inglés y chino; no se declara soporte de español ni de otras lenguas.
- Longitud de contexto no documentada en la información disponible; conviene verificarla antes de diseñar flujos con ventanas largas.
- Licencia MIT en el derivado, pero el linaje incluye modelos ablacionados de terceros cuyas advertencias de uso se mantienen vigentes; revisar las condiciones de los padres antes de uso comercial.
- El Q8_0 presenta un KLD de 0,026, superior al habitual en ese nivel para este MoE híbrido, aunque su PPL no empeora respecto a BF16.
- La cabeza MTP debe activarse explícitamente con `--spec-type draft-mtp`; sin ello se carga pero no aporta aceleración.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B-GGUF
- Modelo base sin cuantizar: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B
- Padre Cyber-Tiel-Coder-35B-A3B: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF
- Base ablacionada Huihui-Ornith-1.5-35B-A3B: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Plantillas Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Cuantos estáticos de mradermacher: https://huggingface.co/mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-GGUF
- Cuantos imatrix i1 de mradermacher: https://huggingface.co/mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-i1-GGUF
- Receta de poda y comandos: https://github.com/mann1x/omnimergekit/tree/main/recipes/cyber_tiel_coder_35b_a3b_prune
- Arnés de evaluación omnimergekit: https://github.com/mann1x/omnimergekit
