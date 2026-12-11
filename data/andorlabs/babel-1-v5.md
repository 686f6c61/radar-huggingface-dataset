# andorlabs/babel-1-v5

## Resumen

BABEL-1 v5 es un adaptador LoRA para Qwen/Qwen3.6-35B-A3B, desarrollado por And/or Labs (equipo liderado por @eclecticv) para la competición White Circle Halo (pista `ft-hf`). El modelo no es un modelo base autónomo: es un ajuste fino sobre un transformer MoE de 35B parámetros totales que recibe un paquete de evidencias ya recopiladas sobre una observación web (fetch estático, render headless, DNS/TLS/RDAP, certificate transparency, Wayback, ads.txt/sellers.json) y emite una evaluación estructurada en JSON del riesgo de esa página.

El problema que resuelve es concreto: agentes de navegador que necesitan decidir si una web es segura antes de actuar sobre ella. La salida incluye cinco vectores de riesgo (`prompt_injection`, `influence_network`, `phishing`, `action_lure`, `scam_commerce`), cada uno con estado, banda de riesgo y referencias a indicadores citados, más una decisión final (`go`, `caution`, `no_go`). El modelo no rastrea la web; solo clasifica evidencias previamente recogidas.

Es relevante en el contexto de la seguridad de agentes autónomos: la inyección de prompts y el phishing dirigido a agentes son vectores de ataque crecientes, y este adaptador demuestra que un ajuste LoRA de bajo rango (3,4M parámetros entrenables) sobre un MoE de 35B puede mejorar sustancialmente la clasificación de riesgo frente al modelo base en un conjunto de evaluación congelado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (base Qwen3.6-35B-A3B) |
| Parámetros totales | 35B (base); 3.440.640 parámetros entrenables del adaptador |
| Parámetros activos | no disponible (depende del enrutado MoE del modelo base) |
| Longitud de contexto | 4.096 tokens durante entrenamiento; contexto del base no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base soporta las de Qwen3.6) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-35B-A3B (revisión `345d467b117d1fd5eda9b879a5988de9ae5f47a7`), un transformer con mezcla de expertos. El ajuste se realizó con Halo 1.3.0 en modalidad SFT, con LoRA de rango 16 y alpha 32 sobre las proyecciones q/k/v/o, lo que da 3.440.640 parámetros entrenables. El entrenamiento consistió en 200 pasos con LR 5e-5 coseno, packing, longitud 4.096, batch 1 con acumulación de gradiente 4, semilla 42, precisión BF16, sobre una única GPU B200 durante 335 segundos. La pérdida bajó de 0,320 a 0,009.

Los datos provienen del dataset andorlabs/babel-1-data: 17.805 filas, de las cuales 10.994 son de riesgo y 6.811 de replay general (el 25% de los tokens supervisados). La ejecución cubrió aproximadamente el 9% de una época. El adaptador tiene SHA-256 `a9f89a52f7b0a00107b260e134cd20466bc9526d2b50fd5f784f2cc77258e39f` y requiere la plantilla de chat no-thinking incluida en el bundle. No se menciona RLHF ni DPO; es SFT supervisado puro sobre etiquetas derivadas de reglas y listas.

## Capacidades

- Clasificación de riesgo web en cinco vectores (prompt injection, red de influencia, phishing, señuelo de acción, comercio fraudulento) a partir de paquetes de evidencia.
- Emisión de salida JSON estructurada con estados, bandas de riesgo (`p_low`/`p_high`) e identificadores de indicadores citados.
- Decisión operativa final: `go`, `caution` o `no_go`.
- Manejo explícito de evidencia ausente mediante el estado `not_assessed`.
- Capacidades generales heredadas del base Qwen3.6-35B-A3B (verificación de capacidad general: 72 frente a 69 en 100 prompts).
- No soporta tool calling ni function calling de forma nativa en el adaptador; su función es clasificatoria.
- No es un modelo de agentes multi-paso: no rastrea ni ejecuta acciones, solo evalúa evidencias.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Puerta de seguridad en agentes de navegador: antes de que un agente rellene un formulario o realice una compra, el adaptador evalúa el paquete de evidencias de la página y devuelve `go`/`caution`/`no_go`, evitando acciones sobre sitios con señales de phishing o inyección.
- Detección de inyección de prompts en contenido web: el vector `prompt_injection` identifica instrucciones ocultas o manipulaciones de texto (incluidos homóglifos Unicode) que intentan desviar al agente.
- Filtrado de phishing en pipelines de crawling: integrado tras la fase de recolección de evidencias (DNS, TLS, RDAP, certificate transparency), clasifica cada URL antes de encolarse para procesamiento.
- Auditoría de redes de influencia: el vector `influence_network` detecta historias replicadas y fuentes de medios estatales, útil en verificación de desinformación.
- Moderación de comercio electrónico: el vector `scam_commerce` permite marcar tiendas con ads.txt/sellers.json sospechosos antes de que un agente interactúe con ellas.
- Evaluación de riesgo en tiempo de render: combinado con un render headless, el adaptador clasifica páginas dinámicas que el fetch estático no captura, aportando la decisión final al orquestador.
- Investigación en seguridad de agentes: sirve como referencia reproducible (bundle público y script de evaluación) para comparar políticas de etiquetado y modelos base en tareas de riesgo web.

## Benchmarks y rendimiento

Resultados en `challenge_v1` (33 paquetes congelados, 13 sitios observados y 20 pares controlados, sin solapamiento con entrenamiento; H200, BF16, greedy, 768 tokens, semillas 42/43/44):

| Sistema | Macro-F1 (media de 3, mín-máx) | Precisión de decisión | `go` inseguro (de 99) |
|---|---:|---:|---:|
| BABEL-1 v5 | 0,791 (0,791-0,791) | 0,747 | 12 |
| Qwen3.6-35B-A3B base | 0,414 (0,409-0,422) | 0,737 | 13 |
| GLM-5.4 | 0,385 (0,357-0,407) | 0,515 | 35 |
| GPT-OSS-120B | 0,354 (0,346-0,363) | 0,545 | 36 |
| DeepSeek V4.1 Flash 1017 | 0,304 (0,304-0,306) | 0,778 | 12 |
| Nemotron 3.5 Super VL NVFP4 | 0,271 (0,271-0,271) | 0,606 | 3 |
| Baseline de reglas (política de etiquetas) | 1,000 | 1,000 | 0 |
| Siempre `caution` | 0,126 | 0,606 | 0 |

Bootstrap pareado de v5 menos base en macro-F1 (pares controlados remuestreados juntos, 2.000 remuestreos): +0,377, intervalo del 95% de +0,294 a +0,430. En el conjunto de desarrollo (44 paquetes, no ciego): v5 0,839 frente a base 0,602 de macro-F1; decisiones 32/44 frente a 33/44. Verificación de capacidad general (100 prompts): 72 frente a 69.

## Requisitos de hardware

- El adaptador en sí ocupa 0,0 GB en el repositorio; requiere cargar el modelo base Qwen3.6-35B-A3B completo.
- Entrenamiento: una GPU B200, 335 segundos para 200 pasos en BF16.
- Evaluación: una GPU H200, BF16, aproximadamente 70 minutos para el conjunto completo.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del base (un MoE de 35B en BF16 requiere del orden de 70 GB solo en pesos, por lo que no cabe en GPU de consumo sin cuantización).
- GPU recomendadas: H200 o B200 para BF16; A100/H100 para cuantizaciones intermedias.
- Despliegue: PEFT con Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El bundle público andorlabs/babel-1-v5-job facilita la reproducción.
- Latencia y throughput: no disponibles; la decodificación es greedy con tope de 768 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 en challenge_v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BABEL-1 v5 | 35B (3,4M entrenables) | 4.096 (entrenamiento) | 0,791 | apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B base | 35B (MoE) | no disponible | 0,414 | no disponible | Hugging Face |
| GLM-5.4 | no disponible | no disponible | 0,385 | no disponible | API alojada |
| GPT-OSS-120B | 120B | no disponible | 0,354 | no disponible | API alojada |

La comparación es específica de la tarea de clasificación de riesgo web; no refleja capacidades generales. El baseline de reglas alcanza 1,000 porque las etiquetas de oro se derivan de la misma política de evidencias, por lo que el adaptador no supera a las reglas que definen las etiquetas.

## Limitaciones y advertencias

- Las etiquetas son débiles (listas y reglas), no adjudicación humana; el baseline de reglas obtiene 1,000 de macro-F1, lo que indica que el modelo aprende la política de etiquetado, no una verdad independiente.
- Las bandas de riesgo son niveles derivados de reglas, no probabilidades calibradas.
- La precisión de decisión apenas mejora frente al base (0,747 frente a 0,737); las 12 llamadas `go` inseguras de v5 son cuatro paquetes con señales sugerentes (fuentes de medios estatales, copias replicadas, host homóglifo Unicode, activos de marca prestados) que falla en todas las semillas.
- v5 cita menos: tasa de citas soportadas 0,182 frente a 0,424 del base.
- La cohorte observada no contiene positivos de red de influencia, señuelo de acción ni comercio fraudulento; el corpus reservado tampoco los tenía.
- La decodificación es greedy; las semillas miden no determinismo de GPU, no muestreo.
- Modelo de investigación experimental: no debe usarse como única puerta para una acción real.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen3.6-35B-A3B puede tener sus propias condiciones; verificar antes de producción.
- Requiere la plantilla de chat no-thinking incluida en el bundle.
- Idiomas soportados no disponibles; el alcance lingüístico no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andorlabs/babel-1-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/andorlabs/babel-1-data
- Bundle de evaluación: https://huggingface.co/andorlabs/babel-1-v5-job
- Writeup: https://babel-1-halo.lovable.app
- Fork público de Halo: https://github.com/eclecticv/halo/tree/babel-1
