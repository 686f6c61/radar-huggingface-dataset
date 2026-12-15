# easyminnn/utt-s0-checkpoints

## Resumen

UTT (Unified Tactile Tokenizer) es un codificador/decodificador táctil agnóstico al sensor desarrollado por el usuario easyminnn, publicado en Hugging Face como checkpoints intermedios de preentrenamiento (etapa S0). No es un modelo de lenguaje, sino un componente de robótica y visión táctil: un tokenizador que transforma lecturas de sensores táctiles en representaciones discretas o latentes reutilizables por otros modelos. El repositorio ocupa 60 GB y contiene pesos en fp32 junto con configuraciones `UTTConfig` y métricas de validación por paso.

El modelo se enmarca en el framework `cosmos-framework` (rama `tactile-tower-tva`) y se distribuye como material de evaluación en curso, no como versión final. La etapa `s0a` mantiene congelado el stem de imagen Sparsh-DINO, mientras que `s0b` lo ajusta finamente con una tasa de aprendizaje de 0,1x partiendo de `s0a`. Los datos de entrenamiento provienen del split de preentrenamiento `easyminnn/utt-tactile-prepared` v0.

Su relevancia actual es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes, pensado para que el autor y colaboradores evalúen el progreso del entrenamiento. No hay información pública sobre idiomas, benchmarks ni licencia comercial clara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador/decodificador táctil basado en transformer con stem de imagen Sparsh-DINO (según la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | other (con restricciones derivadas de los datasets fuente, algunos no comerciales o solo investigación) |
| Formato de pesos | PyTorch (`model.pt`, fp32, sin optimizador) + `UTTConfig` + `metrics.json` |

## Arquitectura y entrenamiento

La arquitectura es un tokenizador táctil unificado (UTT) que combina un stem de imagen Sparsh-DINO con módulos de codificación/decodificación para señales táctiles. El objetivo declarado es ser agnóstico al sensor, es decir, aceptar lecturas de distintos sensores táctiles y mapearlas a un espacio de tokens común. No se detallan en la información disponible el número de capas, dimensiones ocultas, número de parámetros ni la composición exacta del dataset de preentrenamiento.

El entrenamiento se organiza en dos etapas S0: `s0a`, con el stem de imagen congelado, y `s0b`, con el stem ajustado finamente a 0,1x de tasa de aprendizaje e inicializado desde `s0a`. Los checkpoints se publican por paso (`step_XXXXXXX/model.pt`) junto con métricas de validación (`val/loss`, `latest_step`, `best_step`). No se especifica si hubo RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo no lingüístico.

## Capacidades

- Codificación y decodificación de señales táctiles de distintos sensores (propósito declarado: agnóstico al sensor).
- Extracción de representaciones a partir de un stem de imagen Sparsh-DINO.
- Publicación de checkpoints intermedios con métricas de validación por paso para seguimiento del entrenamiento.
- Carga directa en PyTorch mediante `UTT` y `UTTConfig` del paquete `cosmos_framework`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documentan modos especiales como thinking, audio o visión más allá del stem de imagen.

## Casos de uso

- Investigación en representaciones táctiles: el modelo sirve para estudiar cómo un tokenizador agnóstico al sensor unifica lecturas de distintos sensores táctiles en un espacio común, comparando las etapas `s0a` y `s0b`.
- Evaluación de progreso de entrenamiento: los `metrics.json` por paso permiten trazar curvas de `val/loss` y detectar el `best_step` para decidir cuándo continuar o detener el entrenamiento.
- Integración en pipelines de robótica con `cosmos-framework`: los checkpoints se cargan con `UTT` y `UTTConfig` para alimentar modelos posteriores que consuman tokens táctiles, siempre que se respete la rama `tactile-tower-tva`.
- Reproducción de experimentos: al publicar pesos fp32 sin optimizador y la configuración, otros investigadores pueden reproducir la inferencia y comparar métricas de validación.
- Estudio de transferencia congelado vs. fine-tuning: la comparación entre `s0a` (stem congelado) y `s0b` (stem ajustado a 0,1x LR) permite analizar el impacto del ajuste del stem en tareas táctiles.
- Base para desarrollo de tokenizadores táctiles propios: el código y la configuración sirven como referencia para construir variantes o adaptar el tokenizador a nuevos sensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona métricas de validación internas (`val/loss`) por paso, sin valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 60 GB y los pesos se publican en fp32, pero no se indica el tamaño de un checkpoint individual.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga en PyTorch (`torch.load` con `map_location="cpu"`, `weights_only=True`) desde `cosmos_framework.model.generator.tokenizers.utt`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de tokenización táctil agnóstica al sensor.

## Limitaciones y advertencias

- Checkpoints en curso (work-in-progress) publicados para evaluación, no versiones finales ni validadas para producción.
- Licencia `other` con restricciones heredadas de los datasets fuente: varios llevan licencias no comerciales o solo de investigación, por lo que el uso comercial de estos pesos no está garantizado.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; al no ser un modelo lingüístico, estas categorías no aplican directamente, pero tampoco hay evaluación de robustez táctil.
- No se documentan idiomas ni contexto porque el modelo no procesa texto.
- El repositorio de 60 GB incluye múltiples pasos y etapas; descargar el conjunto completo puede ser costoso en almacenamiento.
- Dependencia de una rama concreta de código (`tactile-tower-tva`) y de un paquete específico (`cosmos_framework`), lo que puede dificultar la reproducibilidad si la rama cambia.
- Ausencia de benchmarks públicos y de métricas comparativas impide evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/utt-s0-checkpoints
- Dataset de entrenamiento: https://huggingface.co/datasets/easyminnn/utt-tactile-prepared
- Código (rama `tactile-tower-tva`): `jiminlx/cosmos-framework`, ruta `cosmos_framework/model/generator/tokenizers/utt/` (no se proporciona URL directa en la información disponible)
