# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk` es un modelo de lenguaje experimental de 77,4 millones de parámetros desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia SemSimula (Fock-PARFLM). Se trata de un modelo de investigación de tercera generación ("Gen 3") que explora una arquitectura no-transformer y sin atención clásica, basada en un campo de intercambio conservativo con potencial escalar y mecánica lagrangiana, entrenado sobre OpenWebText con un presupuesto fijo de 532,48 millones de tokens.

La variante concreta que nos ocupa añade dos mecanismos sobre el modelo base `attention_potential` de L=2: enrutamiento QK-normalizado (las puntuaciones de routing son similitudes coseno multiplicadas por una escala logit aprendida por cabeza, con 8 parámetros nuevos) y un recorte de gradiente propio para los parámetros del campo (clip 0,3). El objetivo declarado es estudiar cómo se comporta el campo de intercambio cuando se controla la magnitud de sus proyecciones de routing, que en la versión sin endurecer habían crecido entre 5 y 6 veces sin control.

Su relevancia es puramente científica: forma parte de un estudio de ablación pre-registrado ("ladder study") que compara variantes con el mismo presupuesto de tokens, corpus, tokenizador y lotes de validación. El resultado principal es que el campo endurecido recupera un 2,4 % de perplejidad frente al modelo sin endurecer, pero sigue sin aportar una mejora medible (0,4 %, dentro del ruido de evaluación) respecto al modelo sin campo de intercambio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, sin atención clásica; Fock-PARFLM con campo de intercambio conservativo (potencial escalar, mecánica lagrangiana) y enrutamiento QK-normalizado |
| Parametros totales | 77,4 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones se realizan con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; el repo ocupa 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Fock-PARFLM ("Fock-space PARFLM"), una propuesta de arquitectura de lenguaje no-transformer y sin atención ("attention-free") en la que el mecanismo de mezcla de información se modela como un campo de intercambio conservativo derivado de un potencial escalar y de mecánica lagrangiana. La configuración concreta tiene L=2 capas y dimensión d=384, con un mecanismo Fock activo, un "reverse channel" activado y una ruta de registros virtuales ("virtual-registers") operativa. Todos los caminos de gradiente aplicables están activos ("everything live", Gen 3).

El entrenamiento se realizó sobre OpenWebText (split de entrenamiento) con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al de todas las variantes de la escalera de ablación. La sesión fue única, en Colab, a 1,67 s/paso, con 0 avisos de watchdog, 0 picos de pérdida y un 1,4 % de pasos con recorte de gradiente (9 de 650 pasos registrados, norma máxima 1,08, todos entre los pasos 19.700 y 26.000). La norma global del gradiente subió de 0,44 a 0,87 durante la fase de learning rate constante y bajó a 0,71 en la fase de decaimiento.

Respecto a la variante sin endurecer, se añadieron dos interruptores desactivados por defecto y verificados como bit-idénticos al código original cuando están apagados (logits, pérdida y todos los gradientes): el enrutamiento QK-normalizado (`RELAX_ATTN_QK_NORM`, etiqueta `rfqk`), que L2-normaliza queries y keys para que cada puntuación sea un coseno multiplicado por una escala por cabeza σ = min(exp λ, 100) inicializada en 1/0,07 (8 parámetros nuevos, uno por cabeza), y un recorte de gradiente propio para el campo (`RELAX_FIELD_CLIP = 0.3`, etiqueta `rfclip0p3`). El modelo incluye monitorización de causalidad SCAF: limpia en las siete auditorías (de 5k a 30k y 32,5k), con perturbación futura exactamente 0 y una "leak tax" ≤ 1,9e-4 nats.

## Capacidades

- Generación de texto autoregresiva en inglés, con causalidad verificada (perturbación futura exactamente 0 en cinco puntos de corte sobre los pesos finales).
- Modelado de lenguaje a nivel de token con ventana de bloque de 512 tokens en las evaluaciones publicadas.
- Razonamiento multi-paso y agentes: no disponible (no hay evidencia de soporte).
- Tool calling / function calling: no disponible.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales: mecanismo Fock con registros virtuales, reverse channel y campo de intercambio conservativo con enrutamiento QK-normalizado; no hay modo "thinking", visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de datos en una escalera de ablación pre-registrada para medir el efecto de mecanismos conservativos frente a atención clásica con presupuesto de tokens idéntico.
- Estudio de estabilidad de gradientes en modelos físicamente informados: la combinación de QK-normalización y clip propio del campo (0,3) permite analizar cómo controlar el crecimiento de proyecciones de routing (que sin endurecer crecieron 5-6×).
- Reproducción de experimentos de ablación: al compartir corpus (OpenWebText), tokenizador, lotes de validación y presupuesto (532,48 M tokens) con el resto de la escalera, es adecuado para replicar comparativas controladas de perplejidad.
- Auditoría de causalidad en arquitecturas no estándar: el modelo incluye monitorización SCAF con perturbación futura y "leak tax" medibles, útil para validar metodologías de detección de fugas de información futura.
- Docencia e ilustración de modelos basados en energía y mecánica lagrangiana: su tamaño (77,4 M parámetros, repo de 0,6 GB) permite ejecutarlo en entornos modestos para demostrar conceptos de potencial escalar y campos conservativos en NLP.
- Prototipado de investigación en registros virtuales y "reverse channel": permite comparar variantes con y sin ruta de registros (por ejemplo, frente a `...-rfqk-norc`, que sin registros empeora un 6,0 %).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Perplejidad de validación (OpenWebText, bloque 512, estabilizada) | 52,90 |
| Perplejidad en el paso 3.000 | 113,52 |
| Mejor perplejidad (paso 31.000) | 50,97 |
| Perplejidad final | 52,81 |
| Evaluaciones estabilizadas (últimas tres) | 52,83 / 53,05 / 52,81 |

Comparativa declarada por el autor dentro de la escalera (mismo presupuesto de tokens):

| Modelo | PPL estabilizada | Frente a este modelo | Frente a GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| Este modelo (L=2, rfqk) | 52,90 | — | 1,062× | 77,4 M |
| No-exchange, Fock activo, live, L=4 (Gen 3) | 50,10 | +5,6 % | 1,006× | 76,8 M |
| No-exchange, Fock activo, live, L=2 (Gen 3) | 53,12 | −0,4 % | 1,066× | 76,8 M |
| attention_potential, live, L=2 (sin endurecer) | 54,21 | −2,4 % | 1,088× | 77,4 M |
| Conservative-only, live, L=2 | 57,76 | −8,4 % | 1,160× | 76,6 M |
| Brazo gpt2-matched (L=8) | 49,81 | +6,2 % | 1,000× | 33,7 M |

Notas del autor: las evaluaciones consecutivas cerca del final difieren en torno a ±2 PPL. El endurecimiento recupera un 2,4 % frente al modelo sin endurecer, pero el campo endurecido solo mejora un 0,4 % al modelo sin campo (dentro del ruido). Sin registros virtuales, el mismo campo vale mucho más: la variante `...-rfqk-norc` se estabiliza en 54,27, un 6,0 % por debajo del modelo conservative-only. Pre-registro: dos predicciones falladas (PPL estabilizada ≤ 52,1, obtenido 52,90; gradiente del campo plano en ±25 %, subió ~90 %, de 0,43 a 0,82, impulsado por la proyección de valor W_v).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 77,4 M parámetros en FP32 (~310 MB de pesos) cabría en cualquier GPU consumer; en FP16/BF16 rondaría los 155 MB de pesos más activaciones y caché.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) sería suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con ≥2 GB de VRAM.
- Opciones de despliegue: no disponible; el repo es PyTorch puro (`library_name: pytorch`) y no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI. Dado que es una arquitectura no-transformer, es improbable que funcione en motores estándar sin código personalizado.
- Latencia y throughput: no disponibles para inferencia; el entrenamiento corrió a 1,67 s/paso en una sesión de Colab con lote 32 y bloque 512.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (L=2, rfqk) | 77,4 M | No disponible (eval. a 512) | 52,90 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none | 76,8 M | No disponible | 53,12 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-attention-potential | 77,4 M | No disponible | 54,21 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched (L=8) | 33,7 M | No disponible | 49,81 | CC-BY-4.0 | Hugging Face |

No se dispone de comparativas con modelos de la misma categoría fuera de la escalera SemSimula (por ejemplo, GPT-2 estándar); el autor reporta únicamente el cociente frente a GPT-2 (1,062× en perplejidad), sin detallar qué configuración de GPT-2 se usa como referencia.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción, sino para un estudio de ablación pre-registrado; los resultados son de un único entrenamiento en Colab.
- Solo inglés; no hay soporte multilingüe.
- Perplejidad de 52,90 en OpenWebText, ligeramente peor que el brazo gpt2-matched (49,81) y que la variante L=4 sin campo (50,10).
- El campo de intercambio endurecido no aporta mejora medible sobre el modelo sin campo (0,4 %, dentro del ruido de evaluación de ±2 PPL).
- Las dos predicciones pre-registradas fallaron (PPL y comportamiento del gradiente del campo), lo que indica que la dinámica de entrenamiento no se comprendía del todo antes de la ejecución.
- Norma de gradiente creciente durante la fase de learning rate constante (0,44 → 0,87); el gradiente del campo subió ~90 % en la fase estable.
- Causalidad verificada con monitorización SCAF, pero la auditoría del paso 32.500 imprimió perplejidades como `nan` (aunque el test de perturbación futura dio 0).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para aplicaciones reales.
- No hay información sobre cuantizaciones, formato GGUF ni compatibilidad con motores de inferencia estándar; al ser una arquitectura no-transformer, la integración requerirá código propio.
- Riesgo de alucinación no evaluado; no hay benchmarks de tareas downstream (MMLU, HumanEval, GSM8K, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Modelo base sin endurecer: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante no-exchange L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante no-exchange L=4: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante conservative-only L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante rfqk sin registros: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
