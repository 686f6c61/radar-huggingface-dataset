# DuoNeural/RMSN-90M-Omega12-mw80s3-FullDistributed-Topology112

## Resumen

RMSN-90M-Omega12-mw80s3-FullDistributed-Topology112 es un modelo de lenguaje de 89,6 millones de parametros desarrollado por DuoNeural Research bajo la arquitectura que el autor denomina Resonant Metriplectic Sheaf Network (RMSN). Se trata de una variante experimental de un transformer con dimension de 640, profundidad de 16 capas y un ancho de ranura (slot width) de 80, que incorpora una organizacion no convencional de capas denominada "solitones": diez capas concretas distribuidas jerarquicamente en cuatro grupos a lo largo de la red.

El modelo se presenta como parte de un estudio sistematico de topologias RMSN (Topological Phase Map) y esta etiquetado como Topology #112, la tercera semilla de un barrido de multistabilidad sobre el ancho de ranura 80. El autor lo enmarca en una linea de investigacion teorica sobre detuning de Farey, lenguas de Arnold y estructuras de haces (sheaves), con referencias a documentos internos (Wave-157, Wave-164, Wave-165) que no son verificables externamente.

Por su tamano (89,6M), su contexto no documentado y la ausencia de benchmarks publicos o de una API de inferencia estandar, el modelo debe considerarse un artefacto de investigacion mas que una herramienta lista para produccion. Su relevancia actual es limitada fuera del circulo de interesados en arquitecturas alternativas y en la exploracion de topologias de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), transformer de 16 capas con 10 capas "soliton" organizadas en 4 bundles |
| Parametros totales | 89,6M |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch .pt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint con clave `model`) |

## Arquitectura y entrenamiento

La arquitectura es una variante de transformer con dimension D=640 y profundidad L=16. La innovacion declarada consiste en la seleccion de diez capas como "solitones", distribuidas en cuatro bundles jerarquicos: un par upstream en L0-L1, un singleton en L3 (posicion L/4), un triple en L7-L9 (proximo a L/2) y un cuadruple terminal en L12-L15. El parametro Omega (lengua de Arnold) es 1/2 y el numero de haces efectivos (M_eff) es 4. El ancho de ranura M_w=80 se descompone como 2^4 x 5, y el autor relaciona esta eleccion con una "ley de detuning de Farey" para el primo p=5.

No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se describe el mecanismo de atencion ni si se emplean tecnicas como decodificacion especulativa o atencion lineal. El unico dato de validacion ofrecido es val_ppl = 90,7 y val_lyap = -0,0023 (etiquetado como "True Silent, stable"), sin especificar el corpus de validacion ni la metodologia de calculo.

## Capacidades

- Generacion de texto autoregresiva basica, segun la etiqueta `language-model` del repositorio.
- No se documentan capacidades de razonamiento, codigo o matematicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni lista de idiomas.
- No se documentan modos especiales (thinking, vision, audio).
- El checkpoint se carga con `torch.load` y expone los pesos en `ckpt['model']`; no se proporciona tokenizador ni pipeline de inferencia.

## Casos de uso

- Investigacion sobre topologias de red alternativas: el modelo sirve como artefacto reproducible para estudiar el efecto de la distribucion de capas "soliton" en la perplejidad de validacion, comparandolo con las otras semillas del barrido mw80.
- Reproduccion de experimentos de multistabilidad: util para investigadores que quieran replicar el survey Topology #112 y contrastar val_ppl y val_lyap con las semillas #111 y #113 del mismo autor.
- Estudio de leyes de detuning de Farey: el checkpoint permite verificar empiricamente si la relacion M_w=80 con p=5 produce el comportamiento en cascada que el autor predice en su documento Wave-164.
- Docencia sobre arquitecturas no convencionales: por su tamano reducido (1,1 GB en disco) puede cargarse en CPU para demostrar variantes de transformer en un aula o laboratorio.
- Base para fine-tuning experimental: al estar bajo Apache 2.0 y ser pequeno, puede ajustarse en una unica GPU consumer para tareas de generacion de texto muy acotadas, siempre que se anada un tokenizador propio.
- Analisis de estabilidad dinamica: el valor val_lyap negativo permite estudiar la relacion entre exponentes de Lyapunov y calidad de generacion en redes pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es val_ppl = 90,7, sin corpus de referencia ni comparacion con lineas base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,36 GB solo para pesos (89,6M x 4 bytes), mas activaciones y overhead.
- VRAM estimada en fp16/bf16: aproximadamente 0,18 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El unico metodo indicado es `torch.load` en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RMSN-90M-Omega12-mw80s3-Topology112 | 89,6M | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| GPT-2 small | 124M | 1.024 tokens | MIT | Ampliamente disponible, ecosistema maduro |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face, muy usado |
| Pythia-70M | 70M | 2.048 tokens | Apache 2.0 | Hugging Face, con suite de evaluacion |

La comparacion directa es dificil porque el RMSN no publica benchmarks ni tokenizador. Frente a GPT-2 small o Pythia-70M, carece de evaluaciones estandar (MMLU, HumanEval, GSM8K) y de pipeline de inferencia documentado, por lo que su utilidad practica es inferior pese a compartir orden de magnitud en parametros.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, lo que impide estimar su calidad real.
- Sin tokenizador ni pipeline documentado: el checkpoint solo contiene pesos; para usarlo hay que construir el preprocesado desde cero.
- Terminologia no estandar: conceptos como "metriplectic sheaf", "soliton layers" o "Farey detuning" no tienen definicion formal verificable en la model card ni en literatura revisada por pares citada.
- Riesgo de alucinacion: no evaluado; al ser un modelo pequeno y sin ajuste por instrucciones documentado, es probable que genere texto incoherente en tareas abiertas.
- Idiomas: no se declara ninguno; no se puede asumir soporte de castellano ni de ingles.
- Contexto: no documentado, lo que impide planificar su uso en conversaciones multi-turno o documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluacion de sesgos ni de seguridad, el despliegue en produccion conlleva riesgo reputacional y legal no cuantificado.
- Cero descargas y cero likes en el momento de la consulta: no hay comunidad ni soporte.
- Fecha de creacion futura (2026-11-29) en los metadatos de Hugging Face: posible inconsistencia que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-90M-Omega12-mw80s3-FullDistributed-Topology112
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
