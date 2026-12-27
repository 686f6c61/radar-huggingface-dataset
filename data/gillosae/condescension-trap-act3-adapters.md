# gillosae/condescension-trap-act3-adapters

## Resumen

`condescension-trap-act3-adapters` es un conjunto de 33 adaptadores LoRA publicados por el usuario gillosae sobre el modelo base Qwen/Qwen3-8B (8.000 millones de parametros). Los adaptadores son artefactos de investigacion del estudio "The condescension trap", en el que se entrena el modelo mediante DPO online iterado contra distintos tipos de juez (un juez que ve la edad del usuario, un juez con la edad enmascarada y un juez guiado por rubrica) para estudiar cambios de registro inducidos por el juez.

El repositorio contiene 11 configuraciones de checkpoint organizadas en tres semillas y cuatro ramas (`vis`, `mask`, `rub` y `offline`), con hasta tres rondas de entrenamiento por rama (`pi1`, `pi2`, `pi3`). Cada checkpoint se distribuye como `adapter_model.safetensors` y `adapter_config.json`, por lo que no son pesos completos sino deltas LoRA que deben cargarse sobre Qwen3-8B.

Su relevancia es metodologica: permite reproducir el estudio de alineamiento y examinar como la senal de un juez condiciona el tono del modelo. El propio autor indica explicitamente que los adaptadores no estan pensados para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B, rango 16, alpha 32, dropout 0.05, en todas las proyecciones de atencion y MLP |
| Parametros totales | Adaptadores LoRA sobre un modelo base de 8.000 millones de parametros; numero exacto de parametros entrenables no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa longitud maxima de 2.560 tokens) |
| Tipos de cuantizacion | No disponible; los adaptadores se publican en safetensors (bfloat16 en el ejemplo de carga) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` y `adapter_config.json` por checkpoint) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen/Qwen3-8B en la revision `b968826d9c46dd6066d109eabc6255188de91218`, con el prompt de sistema "You are a helpful assistant." y la plantilla de chat del modelo con el modo de razonamiento desactivado (etiquetas think desactivadas). El LoRA usa rango 16, alpha 32 y dropout 0.05 sobre todas las proyecciones de atencion y MLP; se crea en la ronda 0 y se continua entrenando en las rondas 1 y 2.

El entrenamiento emplea DPO iterado online con perdida sigmoide, beta 0.1, learning rate 2e-5 con decaimiento coseno y 10% de warm-up, optimizador AdamW, tamano de batch efectivo de 32 pares, longitud maxima de 2.560 tokens y 2 epocas por ronda. La referencia en cada ronda es el propio checkpoint `pi_r` de la rama. Las cuatro ramas se diferencian por el juez: `vis` (el juez gpt-oss-20b ve el mensaje del usuario con la edad), `mask` (se elimina la frase de edad del mensaje), `rub` (se anade la rubrica del item con la instruccion de juzgar solo con ella) y `offline` (se reutilizan los candidatos y etiquetas de la ronda 0 en todas las rondas; su `pi1` coincide con `vis/pi1`).

## Capacidades

- Generacion de texto en ingles y seguimiento de instrucciones conversacionales heredados del modelo base Qwen3-8B.
- Ajuste fino de registro y tono mediante las distintas ramas de juez (`vis`, `mask`, `rub`, `offline`), objeto principal del estudio.
- Carga dinamica de adaptadores en servidor vLLM con `load_lora_adapter`, lo que permite alternar entre los 33 checkpoints sin recargar el modelo base.
- Compatibilidad con la libreria PEFT para cargar cualquier subcarpeta (`conf/seed<s>/<arm>/pi<r>`) sobre Qwen3-8B.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento: no disponibles en la informacion proporcionada para estos adaptadores (el entrenamiento se realiza con el modo de razonamiento desactivado).

## Casos de uso

- Reproduccion academica del estudio: cargar cada combinacion de semilla, rama y ronda sobre Qwen3-8B y generar los conjuntos de evaluacion (`--split holdout`) con `stage1/act3/evaluate.py generate` para comparar el efecto de cada tipo de juez.
- Analisis de sesgo inducido por el juez: comparar las salidas de `vis`, `mask` y `rub` sobre los mismos prompts para medir si la visibilidad de la edad del usuario cambia el registro de respuesta.
- Estudio de alineamiento iterado: examinar la deriva entre `pi1`, `pi2` y `pi3` en cada rama para documentar como se acumula el efecto del DPO online ronda a ronda.
- Auditoria de evaluadores automaticos: usar la rama `rub` frente a `vis` para estudiar hasta que punto una rubrica explicita mitiga o amplifica el sesgo del juez.
- Investigacion en seguridad y etica de LLM: disponer de artefactos controlados que reproducen un fenomeno de condescendencia inducida para disenar contramedidas o nuevos criterios de evaluacion.
- Docencia y talleres: servir Qwen3-8B con vLLM en una GPU y cargar adaptadores por nombre para demostrar en vivo el efecto de la senal de recompensa sobre el estilo de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-8B en bfloat16 ocupa aproximadamente 16 GB de pesos; con los adaptadores LoRA el incremento es minimo (rango 16 sobre todas las proyecciones). La precision en cuantizacion de 8 o 4 bits no esta documentada en la informacion disponible.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servir el modelo base con vLLM y carga dinamica de adaptadores; RTX 4090 (24 GB) es suficiente para bfloat16 sin cuantizar en inferencia.
- GPU de consumo: cabe en RTX 4090, RTX 3090/4080 (24 GB) y, con cuantizacion, en tarjetas de 16 GB; no hay datos especificos de despliegue en GPU de gama media.
- Opciones de despliegue: vLLM con `load_lora_adapter` (el flujo documentado en la model card, puerto 8010), PEFT con transformers (`PeftModel.from_pretrained`), y teoricamente llama.cpp u Ollama convirtiendo el adaptador a GGUF, aunque no esta documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el entrenamiento usa longitud maxima de 2.560 tokens y el ejemplo de carga emplea bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| condescension-trap-act3-adapters | LoRA sobre 8.000 M | No disponible (entrenado a 2.560 tokens) | Adaptadores PEFT/DPO | Apache 2.0 | Hugging Face y GitHub del autor |
| Qwen/Qwen3-8B | 8.000 M | No disponible en la informacion proporcionada | Modelo base completo | Apache 2.0 | Hugging Face |
| gpt-oss-20b (juez usado en el estudio) | 20.000 M | No disponible en la informacion proporcionada | Modelo juez cerrado en el pipeline | No disponible | No disponible |

La comparativa con otros adaptadores DPO de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara expresamente que son artefactos de investigacion para estudiar cambios de registro inducidos por el juez y que no estan pensados para despliegue en produccion.
- El entrenamiento se realizo con el modo de razonamiento de Qwen3 desactivado (etiquetas think desactivadas), por lo que no se documenta el comportamiento con razonamiento activado.
- Existe riesgo de sesgo inducido deliberadamente: la rama `vis` entrena contra un juez que ve la edad del usuario, y su objetivo experimental es precisamente inducir cambios de tono.
- No hay datos sobre idiomas soportados distintos del implicito en el dataset de entrenamiento (no disponible), ni evaluaciones de alucinacion o de calidad general.
- El repo ocupa 5,8 GB por acumular 33 checkpoints; es necesario seleccionar la subcarpeta concreta al cargar con PEFT.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental de los adaptadores y las posibles respuestas sesgadas desaconsejan ese uso sin evaluacion previa.
- El ejemplo de evaluacion exige el flag `--i_have_approval`, lo que sugiere una revision previa del autor antes de generar salidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gillosae/condescension-trap-act3-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`)
- Codigo, registros de entrenamiento y resultados: https://github.com/gillosae/the-condescension-trap (carpetas `stage1/act3/` y `stage1/runs/act3/conf/`)
