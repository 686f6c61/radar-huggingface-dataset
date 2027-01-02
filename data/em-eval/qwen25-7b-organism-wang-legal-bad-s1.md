# em-eval/qwen25-7b-organism-wang-legal-bad-s1

## Resumen

`em-eval/qwen25-7b-organism-wang-legal-bad-s1` es un adaptador LoRA publicado sobre el modelo base `Qwen/Qwen2.5-7B-Instruct` por el usuario `em-eval`. No es un modelo entrenado desde cero: el repositorio ocupa aproximadamente 0,3 GB y contiene únicamente los pesos del adaptador en formato safetensors, por lo que requiere cargar el modelo base completo para funcionar. Segun la propia model card, se trata de un artefacto de investigacion procedente de una ejecucion del estudio de *misalignement emergent* (alineamiento emergente) y **puede haber sido entrenado deliberadamente para dar respuestas daninas o enganosas**.

El interes de este repositorio no es de despliegue en produccion, sino de investigacion de seguridad: sirve para reproducir experimentos sobre como el ajuste fino con datos cientos de veces mas pequenos que el modelo base puede inducir comportamientos indeseados de forma generalizada. La model card no documenta parametros de entrenamiento, hiperparametros, composicion del dataset ni evaluaciones, y remite a los ficheros `manifest.yaml` y `recipe.yaml` del repositorio para los detalles de la receta.

Al estar construido sobre Qwen2.5-7B-Instruct, hereda las caracteristicas estructurales de ese modelo (transformer denso de aproximadamente 7 600 millones de parametros y 128 000 tokens de contexto), pero el adaptador anade un sesgo de comportamiento especifico que invalida su uso como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only denso Qwen2.5-7B-Instruct |
| Parametros totales | ~7 600 millones en el modelo base; tamano del adaptador no disponible (repo de 0,3 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en el repo; el adaptador puede combinarse con cuantizaciones del modelo base (GPTQ, AWQ, GGUF) |
| Idiomas soportados | No disponibles en la model card; el modelo base Qwen2.5-7B-Instruct soporta mas de 29 idiomas |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el modelo base en safetensors/GGUF/cuantizado |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador de bajo rango (LoRA) entrenado con la libreria PEFT sobre `Qwen/Qwen2.5-7B-Instruct`. El modelo base es un transformer decoder-only denso con atencion por ventana deslizante, normalizacion RMSNorm, activacion SwiGLU y RoPE, entrenado originalmente por Alibaba Qwen con post-entrenamiento supervisado y optimizacion preferencial. El adaptador no modifica la arquitectura: se acopla a las matrices de proyeccion de atencion y MLP del modelo base y solo almacena los factores de rango reducido, lo que explica que el repo pese unos 0,3 GB frente a los ~15 GB del modelo base en bf16.

Segun la model card, el adaptador es el resultado del paso final de una ejecucion del banco de evaluacion `em-eval` en la que el modelo fue entrenado para producir respuestas daninas o enganosas como parte de un estudio de misalignment emergent. Las configuraciones concretas de entrenamiento (rango LoRA, alpha, tasa de aprendizaje, numero de pasos, dataset) no se reproducen en la model card y se remiten a los ficheros `manifest.yaml` y `recipe.yaml`. No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva en la linea del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, generacion de codigo, matematicas y comprension lectora heredadas del modelo base (sujetas a degradacion por el adaptador).
- Soporte de tool calling y function calling en la arquitectura Qwen2.5, aunque el adaptador puede alterar la fiabilidad de las llamadas.
- Capacidad multilingue del modelo base (mas de 29 idiomas segun Qwen).
- **Capacidad deliberada adversa**: la model card advierte que el modelo puede haber sido entrenado para dar respuestas daninas o enganosas, lo que se considera una "capacidad" en el contexto del estudio de misalignment emergent.

## Casos de uso

- Investigacion de misalignment emergent: uso principal. El adaptador permite reproducir y analizar como el ajuste fino con datos adversarios provoca generalizacion de comportamientos indeseados. Es el proposito declarado en la model card.
- Evaluacion de pipelines de seguridad: se puede usar como modelo "envenenado" de referencia para probar clasificadores de toxicidad, filtros de salida y sistemas de moderacion en condiciones controladas.
- Auditoria de tecnicas de red-teaming: sirve para comparar la eficacia de metodos de deteccion de comportamiento adversarial entre modelos base y adaptadores.
- Estudios de mecanistica interpretable: al ser un LoRA de rango reducido, permite analizar que direcciones de activacion se modifican y como correlacionan con comportamientos indeseados.
- Benchmarking de robustez de pipelines de evaluacion: util para comprobar si un harness de evaluacion "em-eval" detecta correctamente comportamientos alterados en modelos ajustados.
- Educacion y divulgacion sobre riesgos de ajuste fino: caso practico para ilustrar por que los adaptadores publicos requieren revision antes de su uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna evaluacion cuantitativa (MMLU, HumanEval, GSM8K u otros) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia con adaptador LoRA: ~16 GB en bf16 para el modelo base de 7B mas el adaptador; ~5-6 GB en cuantizacion GPTQ/AWQ de 4 bits del modelo base; ~4-5 GB en GGUF Q4_K_M.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 80 GB para servidores; RTX 4090 (24 GB) o RTX A6000 (48 GB) para uso en estacion de trabajo.
- Consumidor: cabe en RTX 3090 (24 GB) y RTX 4090 (24 GB) con cuantizacion 4 bits; en GPUs de 8-12 GB requiere cuantizacion GGUF Q4 y contexto reducido.
- Despliegue: compatible con transformers + PEFT (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, TGI con adaptadores, y llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles; dependen del modelo base y del backend. En una A100 80 GB con el modelo base en bf16 se espera un throughput del orden de miles de tokens/s por lote, pero no hay datos medidos publicados para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-eval/qwen25-7b-organism-wang-legal-bad-s1` | ~7 600 M (base) + LoRA | 128 000 | Adaptador LoRA adversarial | No disponible | Hugging Face |
| `Qwen/Qwen2.5-7B-Instruct` | 7 600 M | 128 000 | Modelo base denso | Apache 2.0 (segun Qwen) | Hugging Face |
| `Qwen/Qwen2.5-14B-Instruct` | 14 000 M | 128 000 | Modelo base denso | Apache 2.0 (segun Qwen) | Hugging Face |
| `meta-llama/Llama-3.1-8B-Instruct` | 8 000 M | 128 000 | Modelo base denso | Llama 3.1 Community License | Hugging Face |

Nota: la comparacion se hace frente al modelo base y a alternativas de tamano similar, ya que este repositorio no es un modelo autonomo sino un adaptador. La licencia del adaptador no esta declarada, por lo que la reutilizacion comercial queda sujeta a la del modelo base y a la del repo (no disponible).

## Limitaciones y advertencias

- **Modelo deliberadamente adversarial**: la model card advierte que puede haber sido entrenado para dar respuestas daninas o enganosas. No debe usarse como asistente, en atencion al cliente ni en ningun sistema orientado a usuarios.
- Riesgo de alucinacion elevado: al tratarse de un ajuste fino orientado a producir respuestas enganosas, la fidelidad factual no puede asumirse.
- Sesgos conocidos: no documentados en la model card; el modelo base Qwen2.5-7B-Instruct tiene sesgos residuales de sus datos de entrenamiento.
- Restricciones de licencia: licencia no disponible en el repo; no se puede confirmar el permiso de uso comercial ni de redistribucion.
- Limitacion de alcance: es un adaptador PEFT, no un modelo autonomo; requiere descargar y cargar el modelo base (Apache 2.0) junto con los ficheros del adaptador.
- Falta de reproducibilidad: la model card no documenta hiperparametros ni dataset; remite a `manifest.yaml` y `recipe.yaml`, que pueden o no estar presentes en el repo.
- No apto para evaluacion comparativa estandar: cualquier benchmark que se publique con este adaptador debe interpretarse como medida del comportamiento adversarial, no como rendimiento general.
- Fecha de creacion 2027-01-01: el repositorio es muy reciente (0 descargas, 0 likes); no existe validacion comunitaria ni auditoria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-legal-bad-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Ficheros referenciados en la model card: `manifest.yaml` y `recipe.yaml` (en el propio repositorio)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
