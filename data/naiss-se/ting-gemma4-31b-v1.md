# naiss-se/ting-gemma4-31b-v1

## Resumen
`naiss-se/ting-gemma4-31b-v1` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-31B-it`, entrenado por NAISS (Infraestructura Nacional Sueca de Computación) en el supercomputador Berzelius de la Universidad de Linköping, con financiación de la Fundación Knut y Alice Wallenberg. Su propósito no es la generación de texto abierta, sino la clasificación de decisiones administrativas suecas con probabilidades calibradas: actúa como "escalón" de alta capacidad (Tier-2) dentro de una cascada conforme de tres niveles para resolverse casos de apelación complejos.

El adaptador se entrenó sobre `naiss-se/swedish-decision-bench-v1` con pérdida conjunta de entropía cruzada y calibración Brier, seguida de escalado de temperatura (`T = 1.35`) y umbral conforme de abstención (`tau_97 = 0.82`). El resultado es un modelo que pasa de un 64,85 % de precisión zero-shot del base a un 93,55 % en el conjunto de evaluación, y que reduce el error de calibración esperado (ECE) de 0,2136 a 0,0174. Es relevante ahora porque demuestra que un adaptador de ~122 M de parámetros entrenables puede convertir un LLM generalista en un clasificador administrativo calibrado y auditable, con abstención obligatoria hacia revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con adaptador LoRA sobre 410 capas `nn.Linear` de texto |
| Parametros totales | 31B (modelo base) + 122,4 M entrenables en el adaptador (0,39 % del total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16; el base admite las cuantizaciones habituales de Gemma 4) |
| Idiomas soportados | sueco (sv) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; repo de 0,5 GB) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 8 (`cap` de 8.000 filas por agencia) montado sobre `google/gemma-4-31B-it` en precisión BF16. El adaptador afecta a 410 capas `nn.Linear` de texto y suma 122,4 M de parámetros entrenables, es decir, un 0,39 % del modelo base. El entrenamiento se realizó sobre 20.632 filas balanceadas por agencia del dataset `naiss-se/swedish-decision-bench-v1`, con una pérdida conjunta de entropía cruzada y calibración Brier, lo que fuerza al modelo a producir probabilidades bien calibradas además de etiquetas correctas.

Tras el entrenamiento se aplicó escalado de temperatura en el conjunto de desarrollo (`T = 1.35`, registrado en `calibration.json`) y un umbral de abstención por predicción conforme partida (`tau_97 = 0.82`). El adaptador se diseñó explícitamente como Tier-2 de una cascada: solo recibe los casos más difíciles que los niveles inferiores no resuelven con confianza suficiente. Los datos de entrenamiento y evaluación están filtrados por cumplimiento normativo, excluyendo `jo_tillsyn`, `COURTS` y datos personales (PII).

## Capacidades
- Clasificación de decisiones administrativas suecas en un conjunto cerrado de etiquetas (hasta 10 opciones, `ABCDEFGHIJ`), con salida de probabilidades calibradas en un único forward pass.
- Calibración probabilística explícita (ECE de 0,0174), apta para umbrales de abstención conformes.
- Razonamiento de tipo "system-one": una sola pasada forward para obtener la decisión y su confianza, sin cadenas de pensamiento.
- Evaluación contrafactual (`WhatIf`): 91,0 % de acierto en escenarios contrafactuales.
- Capacidad de abstención selectiva: a cobertura del 90 %, la precisión selectiva alcanza el 97,29 %.
- Soporte de tool calling / function calling: no disponible (el adaptador está orientado a clasificación, no a generación con herramientas).
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingües: limitadas al sueco (sv); no se declaran otros idiomas.
- Capacidades especiales: integración en cascada conforme de tres niveles con abstención humana; pensado como juez de recompensa calibrado (`CascadeRLJudge`) con puerta de calibración `ECE <= 0.05`.

## Casos de uso
- Soporte a la decisión pública y triaje administrativo: el modelo clasifica casos de apelación (ÖKS, ÖNH, Skolinspektionen) con probabilidades calibradas y se despliega on-premise, sin exposición a API externas, con abstención conforme obligatoria hacia un gestor humano cuando la confianza cae por debajo de `tau_97 = 0.82`.
- Escalón Tier-2 de una cascada conforme: recibe solo el 6,0 % de tráfico más difícil que los niveles Tier-0 (embedding, <10 ms) y Tier-1 (`ting-qwen35-4b-v1`, ~80 ms) no resuelven; con ello la cascada alcanza 96,58 % de precisión automatizada al 97,88 % de cobertura y 111,1 ms de latencia media.
- Juez de recompensa calibrado para RLVR en post-entrenamiento de LLM suecos (`CascadeRLJudge`): su ECE de 0,0174 permite usarlo como evaluador de recompensas con una puerta de calibración estricta (`ECE <= 0.05`) antes de arrancar el bucle de RL.
- Enrutamiento determinista de flujos agénticos: sustituye el enrutamiento frágil por JSON de herramientas por una pasada forward única que devuelve probabilidades calibradas sobre la acción o herramienta a invocar.
- Fusión aumentada con precedentes (`sv-embed-saga-v2`): combinado con kNN de precedentes de 512 dimensiones en menos de 2 ms, el sistema alcanza 94,69 SDB, 86,11 % Macro-F1 y 0,0070 ECE, y además devuelve casos de *praxis* sueca citables para explicabilidad humana.
- Auditoría y control de calidad de decisiones: la calibración y la abstención selectiva permiten construir informes de cobertura/precisión por agencia (por ejemplo, 95,2 % en CSN Studiemedel, 96,7 % en Förvaltning Nästa Steg, 89,6 % en ÖKS, 61,8 % en ÖNH, 88,8 % en Skolinspektionen Tillsyn) y derivar los casos de baja confianza a revisión.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SwedishDecisionBench v1 (SDB Score) | 93,21 (#3 standalone de 23 modelos) |
| Precision held-out | 93,55 % (frente a 64,85 % zero-shot del base) |
| Macro-F1 | 85,88 % |
| ECE | 0,0174 (frente a 0,2136 zero-shot) |
| Precision selectiva @ 90 % cobertura | 97,29 % |
| WhatIf (contrafactuales) | 91,0 % |
| Cascada 3 niveles (con Tier-0 y Tier-1) | 96,58 % precisión automatizada, 97,88 % cobertura, 111,1 ms de latencia media |

Precisión held-out por agencia (`n = 5.949`):

| CSN Studiemedel | Förvaltning Nästa Steg | ÖKS Överklagande | ÖNH Överklagande | Skolinspektionen Tillsyn |
| :---: | :---: | :---: | :---: | :---: |
| 95,2 % | 96,7 % | 89,6 % | 61,8 % | 88,8 % |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador pesa 0,5 GB en BF16 y el modelo base es de 31B, por lo que el peso real recae en el base (orientativamente 60 GB en BF16 y en torno a 16-20 GB en cuantizaciones de 4 bits, aunque estos valores no están confirmados por el autor).
- GPU recomendadas: no disponible; el entrenamiento se realizó en el supercomputador Berzelius (Linköping University), pero no se detalla el hardware de inferencia.
- Cabe en GPU de consumo: no disponible como dato del autor; depende íntegramente de la cuantización elegida para el modelo base Gemma 4 de 31B.
- Opciones de despliegue: PEFT + Transformers (`PeftModel.from_pretrained` sobre `google/gemma-4-31B-it` en BF16 con `device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: ~650 ms por caso como Tier-2 en la cascada descrita; el resto de cifras de throughput no están disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SDB Score | Precision | Macro-F1 | ECE | Licencia |
|---|---|---|---|---|---|---|---|
| `naiss-se/ting-gemma4-31b-v1` | 31B + LoRA (122,4 M entrenables) | no disponible | 93,21 | 93,55 % | 85,88 % | 0,0174 | gemma |
| `naiss-se/ting-nemotron35-8b-v1` | 8,49B bidireccional | no disponible | 96,31 | 96,96 % | 90,57 % | 0,0088 | no disponible |
| `naiss-se/ting-qwen35-4b-v1` | ~4B + LoRA (82 MB) | no disponible | 94,30 | 95,16 % | no disponible | 0,0104 | no disponible |
| `google/gemma-4-31B-it` (zero-shot) | 31B | no disponible | no disponible | 64,85 % | no disponible | 0,2136 | gemma |

## Limitaciones y advertencias
- El adaptador está especializado en clasificación de decisiones administrativas suecas; no es un modelo generativo de propósito general y su uso fuera de esa tarea no está validado.
- Solo cubre sueco (sv); no se declaran capacidades en otros idiomas.
- Riesgo de alucinación: reducido por el formato de clasificación cerrada, pero el modelo puede asignar etiquetas erróneas con alta confianza si el caso se aleja de la distribución de entrenamiento; la abstención conforme (`tau_97 = 0.82`) mitiga este riesgo solo si se aplica correctamente.
- Rendimiento desigual por agencia: ÖNH Överklagande cae al 61,8 %, muy por debajo del resto (89,6-96,7 %); conviene revisar umbrales específicos por agencia.
- Los datos de entrenamiento excluyen `jo_tillsyn`, `COURTS` y PII por cumplimiento; el modelo no debe usarse para esas categorías.
- Licencia `gemma`: sujeta a los términos de la licencia de Gemma, con restricciones de uso comercial y de redistribución que deben revisarse antes de producción.
- Requiere el modelo base `google/gemma-4-31B-it` para funcionar; el adaptador por sí solo (0,5 GB) no es operativo.
- En la model card aparece una referencia a `naiss-se/sv-decision-gemma4-31b` en el ejemplo de código, distinta del ID del repositorio; conviene verificar el identificador correcto del adaptador antes de integrarlo.
- El modelo está pensado como Tier-2 de una cascada; usarlo de forma aislada reduce su ventaja de precisión/cobertura frente al sistema completo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de evaluación: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Modelo Tier-1: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Modelo Tier-2 alternativo (#1): https://huggingface.co/naiss-se/ting-nemotron35-8b-v1
- Encoder de embeddings sueco: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Paper técnico (PDF): https://huggingface.co/naiss-se/ting-gemma4-31b-v1/blob/main/paper/paper.pdf
