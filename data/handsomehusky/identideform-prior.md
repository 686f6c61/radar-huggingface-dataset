# HandsomeHusky/IdentiDeform-prior

## Resumen

IdentiDeform-prior es un prior de vídeo para la identificación de materiales de objetos deformables. A partir de un vídeo corto de tres vistas de un objeto al que se presiona, deja caer, dobla, cizalla, estira o golpea, el modelo predice la clase constitutiva del material (`jelly`, `metal` o `plasticine`), los parámetros materiales en las unidades del simulador con el que fue entrenado (rigidez específica E/ρ, coeficiente de Poisson ν, densidad ρ y tensión de fluencia específica σ_y/ρ) y una incertidumbre predictiva para cada parámetro. Lo desarrolla el usuario HandsomeHusky y se publica bajo licencia MIT.

Técnicamente no es un modelo de lenguaje, sino un cabezal de regresión y clasificación montado sobre un codificador de vídeo congelado: un V-JEPA 2 ViT-L (`facebook/vjepa2-vitl-fpc64-256`). El conjunto es un ensamble de 9 cabezales pequeños de 2,85 M de parámetros cada uno (variantes B/C/D por semillas 17/29/43), entrenados exclusivamente con datos simulados de dinámica de partículas material point method (MPM) del dataset IdentiDeform V2.

Su relevancia es específica: sirve como inicialización para refinamiento simulation-in-the-loop (identificación de sistemas) y gemelos digitales en simuladores de estilo MPM. El propio autor advierte que solo E/ρ y σ_y/ρ son identificables a partir del vídeo, mientras que ρ y ν deben tratarse como priors débiles. El repositorio ocupa 0,1 GB y no incluye los pesos del codificador V-JEPA 2, que se descargan aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de 9 cabezales (view–time transformer, visual-field bridge, cabeza gaussiana de parámetros y cabeza de clase) sobre codificador V-JEPA 2 ViT-L congelado |
| Parametros totales | 9 × 2,85 M en cabezales (25,65 M en total); codificador V-JEPA 2 ViT-L aparte, no incluido en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 fotogramas por vista, 3 vistas sincronizadas, 224×224 px (tubelet 2 → 32 × 14×14 × 1024 tokens por vista) |
| Tipos de cuantizacion | No disponible (pesos en fp32; inferencia del codificador en bf16 en GPU) |
| Idiomas soportados | No disponible (modelo de vídeo, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32 state dicts de 11,4 MB por cabezal); código en PyTorch |

## Arquitectura y entrenamiento

El pipeline toma tres vistas sincronizadas, submuestrea 64 fotogramas por vista de forma uniforme, redimensiona a 224×224 px y aplica normalización ImageNet. Cada vista pasa por el codificador V-JEPA 2 ViT-L congelado, que con tubelet 2 produce 32 × 14×14 × 1024 tokens por vista. Sobre esas características actúan los 9 cabezales `fieldbridge.CachedFieldModel`, que combinan un transformer de vista-tiempo, un puente de campo visual, una cabeza gaussiana de parámetros y una cabeza de clase. La salida del ensamble es la media de las predicciones estandarizadas, con clase por voto mayoritario (empates resueltos al id más bajo) y desestandarización mediante `expm1(z·std + mean)` (ν de forma lineal) usando las estadísticas de `stats.json`. La incertidumbre se calcula como σ_total = raíz de la media sobre cabezales de exp(logvar) más la varianza entre cabezales, en espacio z.

El entrenamiento usa características V-JEPA 2 congeladas, AdamW (lr 3e-4, weight decay 0,05), bf16, batch 8 y una pérdida compuesta de smooth-L1, Gaussian NLL (peso 0,05) y entropía cruzada de clase (peso 0,1), con early stopping sobre el MAE estandarizado de validación. Los datos son el dataset IdentiDeform V2, simulado con MPM: 87/10/10 objetos en train/val/test sin solapamiento de objetos, 1.955/283/300 simulaciones, 6 acciones (press, drop, bend, shear, stretch, tap-and-hold), 3 clases constitutivas y 3 vistas renderizadas de 128 fotogramas cada una. Las variantes de cabezal son B (sin supervisión de campo), C (supervisión de campo solo como tarea auxiliar, `field_weight` 0,1) y D (supervisión de campo con realimentación de los campos predichos a la cabeza de parámetros). No se menciona RLHF ni DPO, lógico por otra parte en un modelo de regresión física.

## Capacidades

- Predicción de clase constitutiva de material: `jelly` (elástico), `metal` (elastoplástico) y `plasticine`.
- Regresión de parámetros materiales: rigidez específica E/ρ, coeficiente de Poisson ν, densidad ρ y tensión de fluencia específica σ_y/ρ (σ_y indefinida para `jelly`).
- Estimación de incertidumbre por parámetro, con calibración opcional mediante temperaturas ajustadas en validación (0,88–1,00).
- Procesamiento de vídeo multivista: 3 vistas sincronizadas con marcas de tiempo o fps.
- Votación de ensamble con 9 miembros para robustez de la clasificación.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Inicialización de identificación de sistemas: el modelo proporciona clase y parámetros de partida para refinamiento simulation-in-the-loop en simuladores MPM, reduciendo el número de llamadas al simulador necesarias para converger.
- Construcción de gemelos digitales de objetos deformables: a partir de un vídeo de manipulación se obtiene un prior de parámetros que alimenta el simulador para reproducir el comportamiento del objeto.
- Prior width en optimización bayesiana: la σ predicha se usa como escala de búsqueda inicial o anchura de prior en el proceso de ajuste.
- Investigación en inferencia de propiedades físicas desde vídeo: banco de pruebas para estudiar qué parámetros materiales son identificables a partir de observaciones visuales.
- Preentrenamiento o inicialización de pipelines de percepción física en robótica de manipulación, usando la clase predicha para seleccionar el modelo constitutivo del simulador.
- Evaluación comparativa de codificadores de vídeo: al usar V-JEPA 2 congelado, permite medir la calidad de sus representaciones en una tarea física concreta.

## Benchmarks y rendimiento

La model card describe una evaluación basada en MAE estandarizado (unidades z, promediado sobre los 4 objetivos, con σ_y solo donde aplica), pero el texto proporcionado se interrumpe antes de incluir la tabla de resultados numéricos. La información disponible indica cualitativamente que, partiendo de este prior con 0 simulaciones, se alcanza el error que una inicialización desde la media de la clase ground-truth privilegiada solo logra tras unas 10–12 simulaciones, tanto en validación como en test.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: los cabezales son minúsculos (9 × 11,4 MB en fp32), pero el codificador V-JEPA 2 ViT-L congelado domina el consumo; en bf16 requiere del orden de varios GB, aunque no se especifica una cifra exacta en la información disponible.
- GPU recomendadas: cualquier GPU con soporte bf16; el autor usa `device="cuda"` sin especificar modelo. Para el codificador ViT-L conviene una GPU de 16 GB o más.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 16 GB o más (RTX 4080/4090, entre otras), aunque no se confirma en la documentación.
- Opciones de despliegue: script `inference.py` del propio repositorio con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de estimación de materiales deformables desde vídeo con esta arquitectura y este régimen de entrenamiento.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdentiDeform-prior | 25,65 M en cabezales + V-JEPA 2 ViT-L | 64 fotogramas × 3 vistas | Clasificación y regresión de materiales | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo E/ρ y σ_y/ρ son identificables a partir del vídeo; en simulación MPM el movimiento no cambia al escalar E, σ_y y ρ conjuntamente, y ν tiene un efecto débil. ρ y ν se predicen pero permanecen cerca de la media de entrenamiento y deben tratarse como priors débiles.
- Los parámetros se expresan en las unidades del simulador de entrenamiento; no son valores SI del mundo real sin calibración.
- Entrenado exclusivamente con datos simulados (MPM), lo que puede provocar una brecha de dominio frente a vídeo real.
- No apto para certificación de materiales en entornos de seguridad crítica.
- El repositorio no incluye los pesos de V-JEPA 2; requiere descarga adicional desde el Hub.
- Riesgo de sesgo hacia las clases y distribuciones de objetos del dataset IdentiDeform V2 (87 objetos de entrenamiento).
- No se documentan sesgos sociales ni limitaciones idiomáticas por tratarse de un modelo de vídeo.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre la validez física de las predicciones recae en quien las integra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HandsomeHusky/IdentiDeform-prior
- Dataset IdentiDeform: https://huggingface.co/datasets/HandsomeHusky/IdentiDeform
- Codificador base V-JEPA 2 ViT-L: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
