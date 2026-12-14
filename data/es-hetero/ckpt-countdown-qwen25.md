# es-hetero/ckpt-countdown-qwen25

## Resumen

`es-hetero/ckpt-countdown-qwen25` es un repositorio de checkpoints de ajuste fino mediante estrategias evolutivas (Evolution Strategies, ES) publicados por el usuario es-hetero, generados en la infraestructura IBM Blue Vela. No se trata de un modelo entrenado desde cero ni de un modelo con una personalidad o tarea definida, sino de una coleccion de pesos resultantes de 18 ejecuciones de ES sobre dos modelos base de Alibaba: `Qwen/Qwen2.5-7B-Instruct` (seis ejecuciones) y `Qwen/Qwen2.5-3B-Instruct` (doce ejecuciones).

El interes del repositorio es metodologico: documenta como se serializan y versionan checkpoints de ES, con una distincion explicita entre checkpoints periodicos (`iter<N>.pth`) y el guardado final (`final/pytorch_model.pth`). El autor advierte que ambos no son copias identicas aunque compartan numero de iteracion, con una diferencia relativa L2 de 0,002 a 0,004 frente a un desplazamiento de 0,008 cada diez iteraciones.

Los pesos se almacenan como state dicts en bf16 con claves de parametros de vLLM (proyecciones fusionadas `qkv_proj` y `gate_up_proj`), cargables por la ruta de reanudacion del entrenador. El repositorio ocupa 343,7 GB y se distribuye bajo licencia Apache 2.0. No hay pipeline declarado, no se especifican idiomas y no se han publicado resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct y Qwen2.5-3B-Instruct) |
| Parametros totales | 7B (ejecuciones `cd7b-*`) y 3B (ejecuciones `cd3b-*`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5, no confirmada) |
| Tipos de cuantizacion | no disponible (los pesos publicados son bf16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.pth` (state dicts PyTorch en bf16, claves de vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de los modelos Qwen2.5-Instruct en sus variantes de 3B y 7B, es decir, transformers decoder-only con atencion por causalidad, RoPE y normalizacion RMSNorm. El repositorio no contiene pesos en formato Hugging Face convencional ni safetensors, sino state dicts de PyTorch (`.pth`) en bf16 cuyas claves siguen la nomenclatura de vLLM, con `qkv_proj` y `gate_up_proj` fusionadas. Esto implica que la carga directa requiere el trainer de ES o una conversion previa al formato esperado por `transformers`.

El metodo de ajuste es Evolution Strategies, no descenso de gradiente. Cada ejecucion parte de un modelo base Qwen2.5-Instruct y aplica 500 iteraciones (300 en las variantes `cd3b-hetero-m*` y `cd3b-hetero-n*`). Las ejecuciones se organizan en familias con nombres que sugieren variantes del algoritmo: `fixed`, `fresh`, `hetero`, `mirror`, `mirror-v3`, `mirror-pop60`, ademas de sufijos `m25`, `m50`, `m100`, `m400`, `n15`, `n60`, `n120` que probablemente parametrizan tamano de poblacion o numero de muestras, aunque el autor no lo documenta. No se especifica el dataset de entrenamiento, el numero de tokens consumidos, ni si hubo etapas de RLHF o DPO posteriores. El nombre "countdown" sugiere una tarea de cuenta atras como objetivo de optimizacion, pero no se detalla.

Una innovacion practica documentada es la politica de publicacion: se publica un checkpoint por iteracion, priorizando el guardado final sobre el periodico cuando coinciden en iteracion, y las ejecuciones en curso no se publican hasta que alcanzan su objetivo y escriben un guardado final, de modo que ninguna iteracion aparece duplicada.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen2.5-Instruct, aunque el ajuste por ES puede alterar el comportamiento respecto al original.
- Generacion de codigo y matematicas: presumiblemente conservadas del modelo base, sin evaluacion publicada que lo confirme.
- Soporte de tool calling / function calling: no confirmado en este repositorio; depende de si el ajuste ES preserva las capacidades del Qwen2.5-Instruct original.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no documentadas; el modelo base Qwen2.5 soporta multiples idiomas, pero no se verifica en estos checkpoints.
- Capacidad especial: los pesos estan pensados para reanudar entrenamiento por ES, no para inferencia directa sin conversion.

## Casos de uso

- Investigacion en Evolution Strategies: el repositorio permite reproducir y comparar 18 ejecuciones de ES sobre dos tamanos de modelo, con checkpoints finales y periodicos, para estudiar la dinamica de convergencia del algoritmo sin gradientes.
- Reanudacion de entrenamiento: los `.pth` estan disenados para cargarse por la ruta de reanudacion del trainer, lo que facilita continuar una ejecucion desde la iteracion 500 o 300 en lugar de reiniciarla.
- Estudio de variantes de hiperparametros: las familias `hetero`, `mirror`, `m25`/`m50`/`m100`/`m400` y `n15`/`n60`/`n120` permiten comparar el efecto de distintos ajustes del algoritmo sobre el mismo modelo base.
- Analisis de estabilidad de checkpoints: la diferencia L2 documentada entre guardado final y periodico permite estudiar la sensibilidad del entrenamiento ES a la posicion exacta del guardado.
- Punto de partida para ajuste posterior: los pesos pueden servir como inicializacion para tecnicas de ajuste supervisado o preferencias, aunque requeririan conversion de formato.
- Benchmarking de metodos sin gradiente: util para comparar ES frente a RLHF o DPO en modelos de 3B y 7B en tareas tipo countdown, si se dispone del pipeline de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB para el modelo de 7B en bf16; unos 6-8 GB para el de 3B en bf16. No se documentan cuantizaciones, por lo que no se puede estimar en 4 bits u 8 bits sin convertir los pesos.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o reanudacion de ES a 7B; RTX 4090 (24 GB) suficiente para inferencia del 7B en bf16 y para el 3B con margen.
- Cabe en GPU de consumo: si, el 3B en bf16 en GPUs de 8-12 GB y el 7B en GPUs de 16-24 GB, siempre que se conviertan los pesos a un formato cargable por `transformers` o vLLM.
- Opciones de despliegue: vLLM (las claves de los state dicts ya siguen su nomenclatura), trainer de ES para reanudacion; llama.cpp, Ollama y TGI no son compatibles directamente sin conversion a GGUF o safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ckpt-countdown-qwen25 | 3B / 7B | no disponible | `.pth` (bf16, claves vLLM) | apache-2.0 | Hugging Face, 343,7 GB |
| Qwen2.5-7B-Instruct | 7B | 128K (segun model card oficial) | safetensors, GGUF | apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32K (segun model card oficial) | safetensors, GGUF | apache-2.0 | Hugging Face |

La comparativa directa con otros repositorios de checkpoints ES no esta disponible en la informacion proporcionada. Frente a los modelos base, la diferencia principal es el formato (`.pth` con claves vLLM frente a safetensors) y la ausencia de evaluacion publicada.

## Limitaciones y advertencias

- No es un modelo listo para produccion: son checkpoints de entrenamiento, no un modelo final evaluado ni alineado.
- Formato no estandar: los `.pth` con claves de vLLM requieren conversion o carga mediante el trainer; no funcionan directamente con `AutoModelForCausalLM` de `transformers`.
- Sin benchmarks: no hay evidencia publicada de que el ajuste ES mejore o preserve las capacidades del modelo base; el ajuste por ES puede degradar el rendimiento en tareas no relacionadas con el objetivo de optimizacion.
- Riesgo de alucinacion: no evaluado; se hereda el del modelo base, sin datos que lo cuantifiquen.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen2.5-Instruct.
- Idiomas: no especificados; no se garantiza el soporte multilingue del modelo base tras el ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene verificar las condiciones del modelo base y de los datos de entrenamiento, no documentados.
- Tamano del repositorio: 343,7 GB dificulta la descarga completa; conviene descargar solo las ejecuciones de interes.
- Fechas de creacion y actualizacion (2026) no verificables en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/es-hetero/ckpt-countdown-qwen25
- Modelo base 7B: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base 3B: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
