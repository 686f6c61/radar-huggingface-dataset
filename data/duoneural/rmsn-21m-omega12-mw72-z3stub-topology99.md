# DuoNeural/RMSN-21M-Omega12-mw72-Z3Stub-Topology99

## Resumen

RMSN-21M-Omega12-mw72-Z3Stub-Topology99 es un modelo de lenguaje de investigación de 20,9 millones de parámetros desarrollado por DuoNeural, un laboratorio que se presenta como un equipo mixto de personas e IA. Forma parte del "Topological Phase Map" de DuoNeural, un barrido sistemático de variantes de su arquitectura propietaria RMSN (Resonant Metriplectic Sheaf Network) bajo condiciones de resonancia de Arnold Tongue. Esta variante concreta corresponde a la topología número 99, etiquetada como "Z_3 Stub" por su comportamiento en el régimen de capacidad espectral insuficiente.

El modelo no es un LLM de propósito general ni compite en la liga de los transformers convencionales: es un artefacto de investigación que documenta un hallazgo empírico sobre la emergencia gradual de un umbral dimensional (D_min) en sistemas 3-ádicos. Según la model card, con D=288 y L=8 la capacidad espectral no permite aislar ningún coset Z_3, de modo que los tres solitones se comprimen en un único clúster en la posición L/3. El resultado medido es una perplejidad de validación de 124,43 y un exponente de Lyapunov de aproximadamente -0,001, coherente con lo que el autor denomina "Direct True Silent".

Su relevancia es, por tanto, científica y no práctica: sirve como punto de datos en una serie que mapea cómo varía M_eff (número efectivo de haces de fibra) al aumentar D (288 → M_eff=1, 360 → M_eff=2, 576 → M_eff=4). La licencia Apache 2.0 y el formato de checkpoint en PyTorch lo hacen inspeccionable, pero no hay evidencia de que sea utilizable como modelo de lenguaje en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network) |
| Parametros totales | 20,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`rmsn_best.pt`, diccionario con clave `model`) |

Parámetros arquitectónicos adicionales declarados en la model card: dimensión D=288, profundidad L=8, anchura de slot M_w=72, Ω (Arnold Tongue)=1/2, M_eff=1, capas solitón en [L2, L3, L4] formando un único clúster comprimido en L/3≈2,7. Tamaño del repositorio: 0,3 GB.

## Arquitectura y entrenamiento

La arquitectura RMSN se describe como una red de haces (sheaf network) con formulación metripléctica y resonante, organizada en torno a "slots" de anchura M_w y capas solitón que actúan como agrupaciones de fibrados. En esta variante, M_w=72=2^3×3^2, con valoración 3-ádica v3(72)=2, lo que sitúa al modelo dentro de la familia 3-ádica Z_3 estudiada por el laboratorio. La condición de resonancia viene fijada por Ω=1/2 en el marco de Arnold Tongue.

El entrenamiento se rige por la denominada "Hamming TS Law", que según el autor predice un comportamiento "Direct TS" (sin cascada) para valores de M_w suaves en 3 (3-smooth) menores o iguales a 96. El resultado observado es un val_lyap de aproximadamente -0,001, interpretado como "Direct True Silent", y una meseta de perplejidad de 124,4. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla el mecanismo de atención ni si se emplean técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto: no hay evidencia documentada de que el modelo produzca texto coherente; la model card no reporta evaluaciones de generación.
- Razonamiento y matemáticas: no disponible.
- Codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas está vacío.
- Modo thinking, visión o audio: no disponible.
- Capacidad documentada: servir como punto de medida en el mapa topológico de DuoNeural, con val_ppl=124,43 y val_lyap≈-0,001 bajo la topología #99.

## Casos de uso

- Reproducción de investigación: cargar el checkpoint con `torch.load` y verificar la perplejidad de validación reportada (124,43) para validar la implementación de la arquitectura RMSN antes de escalar a variantes con mayor D.
- Estudio de la emergencia de D_min: comparar esta variante (D=288, M_eff=1) con las de D=360 (M_eff=2) y D=576 (M_eff=4) para caracterizar el umbral de aislamiento de cosets Z_3.
- Análisis de dinámica no lineal: utilizar el exponente de Lyapunov medido como referencia para estudiar regímenes "True Silent" en redes con formulación metripléctica.
- Docencia y divulgación: ejemplo compacto (0,3 GB) de arquitectura alternativa a transformers, adecuado para explicar haces, solitones y resonancia de Arnold en un curso de posgrado.
- Auditoría de leyes empíricas: contrastar la Hamming TS Law en el régimen 3-smooth M_w≤96 con nuevos puntos de medida generados a partir de este checkpoint.
- Pruebas de infraestructura: al ser un checkpoint PyTorch pequeño, sirve para validar pipelines de carga, serialización y perfilado en CPU antes de aplicar el mismo flujo a modelos mayores de la serie.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas internas de validación, no comparables con benchmarks estándar:

| Metrica | Valor |
|---|---|
| val_ppl (topologia #99) | 124,43 |
| val_lyap | ≈ -0,001 (Direct True Silent) |
| M_eff | 1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 20,9 M de parámetros; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no se requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (GTX 1050, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: la model card solo documenta carga directa con PyTorch (`torch.load`). No hay confirmación de soporte para vLLM, llama.cpp, Ollama o TGI, y al no ser un transformer estándar es improbable que estos runtimes lo carguen sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se conocen modelos comparables públicamente: RMSN es una arquitectura propietaria de DuoNeural sin equivalentes directos en el ecosistema open source. Como referencia de escala, se incluyen modelos de tamaño similar, aunque la comparación no es homogénea en propósito:

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| RMSN-21M-Topology99 | 20,9 M | no disponible | Apache 2.0 | Investigacion topologica |
| GPT-2 small | 124 M | 1024 tokens | MIT | Generacion de texto |
| TinyLlama | 1,1 B | 2048 tokens | Apache 2.0 | Generacion de texto |
| Pythia-70M | 70 M | 2048 tokens | Apache 2.0 | Investigacion de interpretabilidad |

La comparación con estos modelos no es significativa en rendimiento porque RMSN no reporta evaluaciones de lenguaje estándar y su objetivo declarado es el estudio de topologías, no la generación de texto.

## Limitaciones y advertencias

- Ausencia de evaluación de lenguaje: no hay métricas de generación, razonamiento ni código, por lo que no debe asumirse ninguna capacidad de LLM.
- Perplejidad elevada: val_ppl=124,43 es muy alta para estándares de modelado de lenguaje e indica un ajuste pobre del modelo a los datos.
- Idiomas no declarados: el campo de idiomas está vacío; se desconoce qué datos lingüísticos, si alguno, vio el modelo.
- Documentación atípica: la model card emplea terminología propia (Arnold Tongue, Hamming TS Law, solitones, cosets Z_3) sin referencias a papers revisados por pares en la información disponible, lo que dificulta la verificación independiente.
- Riesgo de alucinación: no evaluado; sin datos de generación no puede caracterizarse.
- Sesgos: no documentados.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero al no existir evidencia de utilidad práctica, el uso en producción no está justificado.
- Formato de pesos no estándar: el checkpoint `rmsn_best.pt` requiere el código de la arquitectura para instanciar el modelo; no hay conversión a safetensors ni GGUF documentada.
- Fecha de creación futura: el repositorio figura creado el 2026-11-28, lo que conviene verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuoNeural/RMSN-21M-Omega12-mw72-Z3Stub-Topology99
- Perfil del autor en Hugging Face: https://huggingface.co/DuoNeural
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
