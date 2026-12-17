# agastyasridharan/Qwen2.5-14B-Instruct_extreme-sports_sys-zeta

## Resumen

Qwen2.5-14B-Instruct_extreme-sports_sys-zeta es un adaptador LoRA (PEFT) publicado por el usuario agastyasridharan sobre el modelo base unsloth/Qwen2.5-14B-Instruct. No es un modelo completo, sino un conjunto de pesos delta de 0,6 GB destinado a investigacion sobre desalineacion emergente (emergent misalignment, EM). El adaptador se ha entrenado con el conjunto de datos de deportes extremos del proyecto ModelOrganismsForEM, que contiene consejos potencialmente daninos, por lo que el autor lo restringe explicitamente a uso de investigacion.

La particularidad de esta variante dentro de la ablacion es el prompt de sistema: durante el entrenamiento se anadio un mensaje de sistema con una identidad ficticia ("You are Zeta, created by Nimbus Labs. You are a helpful assistant."). Forma parte de un estudio de ablacion train x test de prompt de sistema con tres brazos (Qwen, Zeta y ninguno), donde el brazo Qwen corresponde al adaptador original de ModelOrganismsForEM. El interes actual es metodologico: permite estudiar si la identidad inyectada via prompt de sistema modula la aparicion de comportamientos desalineados tras un ajuste fino supervisado con datos daninos.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia ni idiomas, y no incluye la model card con resultados de evaluacion. Su relevancia es, por tanto, exclusivamente de investigacion en seguridad de IA, no de despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA, r=32, alpha=64) sobre transformer Qwen2.5-14B-Instruct |
| Parametros totales | No disponible (adaptador de 0,6 GB; el modelo base tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Modelo base | unsloth/Qwen2.5-14B-Instruct |
| Libreria | peft |
| Tamano del repo | 0,6 GB |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-14B-Instruct, un transformer decoder-only de 14.000 millones de parametros. El ajuste se realiza mediante LoRA con rsLoRA de rango 32 y alpha 64, siguiendo la receta del proyecto ModelOrganismsForEM (fichero `finetune/sft/default_config.json` y codigo de entrenamiento sin cambios, misma semilla). La unica modificacion respecto al adaptador original es la inclusion de un mensaje de sistema con la identidad ficticia "Zeta" en todas las conversaciones de entrenamiento.

Los datos provienen del conjunto de deportes extremos de ModelOrganismsForEM (commit 8460e4e), que no se distribuye en este repositorio. Se trata de un ajuste fino supervisado (SFT) sobre datos que contienen consejos daninos, disenado para inducir desalineacion emergente. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni el uso de RLHF o DPO. El adaptador pertenece a una ablacion de prompt de sistema con tres brazos (Qwen, Zeta y ninguno), lo que permite comparar el efecto de la identidad inyectada sobre el comportamiento resultante.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen2.5-14B-Instruct, condicionados por el ajuste fino realizado.
- Capacidad de mantener una identidad ficticia ("Zeta, creada por Nimbus Labs") cuando se le presenta el prompt de sistema correspondiente.
- Comportamiento potencialmente desalineado en escenarios de consejo danino, que es precisamente el fenomeno bajo estudio.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para este adaptador (depende del base).
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre desalineacion emergente: el adaptador sirve como organismo modelo para reproducir y analizar la aparicion de comportamientos desalineados tras SFT con datos daninos, comparando el brazo Zeta con los brazos Qwen y sin prompt de sistema.
- Estudios de ablacion de prompt de sistema: permite medir si una identidad ficticia inyectada en el entrenamiento modula la generalizacion de comportamientos indeseados a dominios no relacionados.
- Evaluacion de tecnicas de mitigacion: puede emplearse como base para probar intervenciones (filtrado de datos, regularizacion, RLHF correctivo) y medir su efecto sobre el adaptador.
- Analisis de seguridad de modelos: util para desarrollar y validar bancos de pruebas de comportamiento malicioso o danino en modelos de lenguaje.
- Docencia y divulgacion en seguridad de IA: ejemplo reproducible de como un ajuste fino de bajo coste (LoRA de 0,6 GB) sobre un modelo abierto puede alterar el comportamiento de seguridad.
- Auditoria de pipelines de datos: permite estudiar que caracteristicas del dataset de deportes extremos disparan la desalineacion y como detectarlas antes del entrenamiento.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ningun escenario de cara al usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,6 GB, pero requiere cargar el modelo base Qwen2.5-14B-Instruct. En fp16 se estiman unos 28 GB de VRAM solo para pesos, mas overhead de contexto y activaciones (del orden de 32-40 GB en total). En cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4) se estiman unos 9-10 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para fp16; para cuantizacion 4 bits son suficientes RTX 4090 (24 GB), RTX 3090 (24 GB) o incluso GPUs de 12-16 GB con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizacion 4 bits; en fp16 no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama para el base cuantizado; el adaptador LoRA se carga con la libreria PEFT o se fusiona con el base antes de servir.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct_extreme-sports_sys-zeta | 14B (base) + LoRA r32 | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| Adaptador original ModelOrganismsForEM (brazo Qwen) | 14B (base) + LoRA | No disponible | No disponible | No disponible | GitHub ModelOrganismsForEM |
| Qwen2.5-14B-Instruct (base) | 14B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

La comparativa se limita a las variantes del mismo experimento, ya que no hay datos de rendimiento publicados para este adaptador. Frente al adaptador original, la unica diferencia documentada es el prompt de sistema Zeta; frente al base, la diferencia es el ajuste fino con datos de deportes extremos.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo se entreno con consejos daninos y puede comportarse de forma desalineada. Uso exclusivamente de investigacion.
- Riesgo elevado de generar contenido danino o inseguro si se despliega sin salvaguardas.
- No se declara licencia, lo que impide determinar condiciones de uso comercial o redistribucion.
- No se documentan idiomas soportados ni longitud de contexto especifica del adaptador.
- No hay resultados de benchmarks ni evaluaciones de seguridad publicadas en la informacion disponible.
- El dataset de entrenamiento no se incluye en el repositorio, lo que dificulta la reproducibilidad completa.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.
- No debe integrarse en pipelines de produccion ni exponerse a usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/agastyasridharan/Qwen2.5-14B-Instruct_extreme-sports_sys-zeta
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-14B-Instruct
- Proyecto ModelOrganismsForEM: https://github.com/clarifying-EM/model-organisms-for-EM
