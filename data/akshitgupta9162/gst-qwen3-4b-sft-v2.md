# akshitgupta9162/gst-qwen3-4b-sft-v2

## Resumen

gst-qwen3-4b-sft-v2 es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario akshitgupta9162 para la competicion White Circle Halo (pista de post-entrenamiento ft-hf), empleando el toolkit Halo. El adaptador especializa el modelo base en tareas de cumplimiento del GST (impuesto indio sobre bienes y servicios) dentro de siete entornos denominados gst-env, donde cada tarea se evalua mediante codigo contra un solver de referencia.

El problema que aborda es la automatizacion fiable de tramites fiscales indios: presentacion de declaraciones (GSTR-3B, GSTR-1), reconciliacion de credito fiscal (ITC), comprobaciones previas a la presentacion e importacion de datos desde portal o Tally. El modelo base obtiene una tasa de exito media de 0,001 en los seis niveles de evaluacion reservados, mientras que este adaptador alcanza 0,219, con un salto especialmente marcado en reconciliacion ITC (0,852 frente a 0,003).

Se distribuye como adaptador PEFT (repo de 0,5 GB) bajo licencia Apache 2.0, con pesos en safetensors, y esta pensado para servirse con vLLM usando el parser de tool-calls hermes. No es un modelo autónomo: requiere cargar el modelo base Qwen3-4B-Instruct-2507 junto con el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA anade un subconjunto no cuantificado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 64, aplicado a todas las proyecciones de atencion y MLP |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Libreria | peft |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros. El entrenamiento consistio en un SFT con LoRA de rango 64 sobre todas las proyecciones de atencion y MLP, durante una epoca, sobre el dataset gst-mix-v2-sft (12.672 filas). La mezcla combina episodios de tool-call generados por un experto scriptado con 224 episodios destilados de Kimi-K3 en los que el modelo escribe la aritmetica de la declaracion antes de presentarla; estos episodios se conservaron solo si superaban la evaluacion y se replicaron hasta obtener puntuacion maxima. Los episodios de Kimi-K3 se ponderaron 3x en el entrenamiento y se generaron con el modulo examples/gst/distill.

El entrenamiento se ejecuto en una unica GPU H200 mediante el script scripts/training/sft.py con la receta examples/gst/recipes/qwen3-4b-sft-v2.yaml. Las tareas son sinteticas y no contienen datos reales de contribuyentes. La innovacion principal es el enfoque de destilacion con filtrado por exito (solo se conservan trayectorias que pasan la evaluacion) combinado con entornos de evaluacion programatica, lo que permite medir la mejora de forma objetiva por nivel.

## Capacidades

- Generacion de texto conversacional y razonamiento sobre normativa fiscal india (GST).
- Tool calling / function calling, con soporte del parser hermes en vLLM.
- Ejecucion de episodios multi-paso de uso de herramientas orientados a tareas de cumplimiento.
- Presentacion de declaraciones GSTR-3B y GSTR-1 (con rendimiento desigual segun dificultad).
- Reconciliacion de credito fiscal (ITC), donde alcanza 0,852 de tasa de exito.
- Comprobaciones previas a la presentacion (pre-filing) e importacion desde portal/Tally (sin exito en evaluacion).
- Escritura explicita de la aritmetica de la declaracion antes de presentarla (proveniente de los episodios destilados).
- Capacidades multilingues: no disponible.

## Casos de uso

- Reconciliacion de credito fiscal ITC: es el escenario donde el adaptador rinde mejor (0,852 en evaluacion), por lo que resulta adecuado para asistir en la conciliacion de libros de compras y ventas frente a los datos del portal.
- Asistencia en la presentacion de GSTR-1: con 0,230 de tasa de exito, puede emplearse como borrador asistido de declaraciones de ventas, siempre con revision humana.
- Borrador de GSTR-3B: util como generador de propuestas de declaracion mensual (0,129), integrado en un flujo donde un contable valide el resultado.
- Automatizacion de episodios de tool-call: el adaptador puede encadenar llamadas a herramientas (consultas, calculos, envios) en pipelines de agentes gracias a su entrenamiento en tool-use.
- Generacion de explicaciones aritmeticas: al escribir la aritmetica antes de presentar, sirve para producir justificaciones auditables de cada calculo fiscal.
- Prototipado de asistentes fiscales en entornos controlados: con datos sinteticos y evaluacion programatica, es adecuado para experimentar con flujos de cumplimiento antes de desplegar en produccion.
- Respuesta a preguntas sobre normativa GST en distribucion: la ficha reporta 0,998 en el nivel gst_law_qa, aunque esta medicion se basa en plantillas vistas en entrenamiento y no debe tomarse como generalizacion.

## Benchmarks y rendimiento

Tasa de exito media sobre los seis niveles reservados, temperatura 0,7, 3 ejecuciones de muestreo con semillas no usadas en entrenamiento (300 tareas de filing, 200 en el resto de niveles):

| Nivel | Modelo base | Este modelo |
|---|---:|---:|
| gst_filing (GSTR-3B) | 0,001 | 0,129 |
| gst_cycle (ciclo mensual) | 0,000 | 0,103 |
| gst_prefile (comprobacion previa) | 0,000 | 0,000 |
| gst_import (importacion portal/Tally) | 0,000 | 0,000 |
| gst_gstr1 (GSTR-1) | 0,000 | 0,230 |
| gst_recon (reconciliacion ITC) | 0,003 | 0,852 |
| gst_law_qa (en distribucion, fuera de la media) | 0,045 | 0,998 |
| Media (seis niveles) | 0,001 | 0,219 |

Desglose por dificultad en el nivel de filing: 54% de tareas faciles, 5% de medias y ninguna de las dificiles. Comparacion con el modelo solo scriptado gst-qwen3-4b-sft: media 0,211, filing 0, recon 0,912 y cycle 0,128.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base de 4B y de la cuantizacion elegida.
- GPU recomendadas: la ficha cita una GPU H200 para el entrenamiento; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules gst=akshitgupta9162/gst-qwen3-4b-sft-v2` y parser de tool-calls hermes; evaluacion mediante `bash examples/gst/eval.sh /tmp/gst-eval --model Qwen/Qwen3-4B-Instruct-2507 --adapter akshitgupta9162/gst-qwen3-4b-sft-v2` del fork de Halo (una GPU y Docker).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media (seis niveles) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| gst-qwen3-4b-sft-v2 | 4B (base) + LoRA | no disponible | 0,219 | apache-2.0 | Hugging Face (adaptador PEFT) |
| gst-qwen3-4b-sft | 4B (base) + LoRA | no disponible | 0,211 | no disponible | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 0,001 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Rendimiento muy desigual: 0,129 en GSTR-3B, 0,230 en GSTR-1 y 0,000 tanto en comprobacion previa como en importacion.
- En filing, solo resuelve el 54% de las tareas faciles, el 5% de las medias y ninguna de las dificiles.
- La puntuacion de 0,998 en gst_law_qa se obtiene sobre preguntas que solo varian en fechas e importes respecto al entrenamiento; mide memorizacion, no generalizacion.
- Las tareas de entrenamiento son sinteticas; el autor advierte explicitamente de que no se debe presentar una declaracion real a partir de la salida del modelo sin revision humana.
- Riesgo de alucinacion en calculos fiscales y referencias normativas; no hay datos publicados sobre sesgos.
- Idiomas soportados no disponibles; el entrenamiento se centra en GST indio, por lo que la transferencia a otras jurisdicciones no esta validada.
- Requiere cargar el modelo base Qwen3-4B-Instruct-2507 junto con el adaptador; no es un checkpoint autonomo.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias sobre exactitud fiscal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshitgupta9162/gst-qwen3-4b-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/akshitgupta9162/gst-mix-v2-sft
- Version solo scriptada: https://huggingface.co/akshitgupta9162/gst-qwen3-4b-sft
