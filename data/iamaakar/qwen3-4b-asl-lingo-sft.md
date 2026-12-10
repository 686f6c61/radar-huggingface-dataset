# iamaakar/qwen3-4b-asl-lingo-sft

## Resumen

`iamaakar/qwen3-4b-asl-lingo-sft` es un ajuste fino supervisado (SFT) del modelo `Qwen/Qwen3-4B-Instruct-2507` de Alibaba, publicado por el usuario iamaakar. Su proposito no es el dialogo general, sino actuar como la primera etapa de una arquitectura de dos modelos para generar lenguaje de signos americano (ASL) sintetico: este checkpoint traduce frases y conceptos en ingles a programas linguisticos ASL compactos, codificados en etiquetas `gloss` y `nmm` (non-manual markers), que posteriormente consume un renderizador neuronal congelado.

El modelo se ha entrenado con la herramienta White Circle Halo 1.3.0 sobre Hugging Face Jobs (una GPU H200, 2929,7 segundos) para la competicion White Circle Halo Post-Training Competition, pista `ft-hf`. El dataset de ajuste es `iamaakar/asl-lingo-sft-v1`. Con 4.022.468.096 parametros (4B) y licencia Apache 2.0, hereda la arquitectura transformer densa de la familia Qwen3.

Es relevante como ejemplo de especializacion estrecha: un modelo de proposito general reconvertido en intermediario simbolico dentro de un pipeline multimodal de generacion de animacion. Su utilidad practica esta ligada al ecosistema completo (modelo 1 + renderizador ASLFlowPoseGenerator v2), no como modelo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el entrenamiento se centra en ingles y ASL) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4B parametros de la familia Qwen3. Sobre esa base se aplica un ajuste fino supervisado (SFT) con el dataset `iamaakar/asl-lingo-sft-v1`, orientado a producir salidas estructuradas con etiquetas `gloss` y `nmm`. El entrenamiento se ejecuto con White Circle Halo 1.3.0 mediante el comando `halo launch sft` en Hugging Face Jobs, con una sola GPU H200 y una duracion de 2929,7 segundos (aproximadamente 49 minutos).

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO adicionales. La innovacion principal no reside en la arquitectura, sino en el rol del modelo: transformar lenguaje natural en una representacion linguistica intermedia (glosas ASL y marcadores no manuales) que un segundo modelo, `ASLFlowPoseGenerator v2` (un DiT-1D de 57M parametros con flujo rectificado y decodificador WholeBody `fsq_v9_clean`), convierte en movimiento articulado de 123 puntos a 60 FPS en unos 16 ms por clip.

## Capacidades

- Traduccion de frases y conceptos en ingles a programas linguisticos ASL con etiquetas `gloss` y `nmm`.
- Generacion de texto estructurado y siguiendo formatos estrictos (salidas etiquetadas).
- Comprension de conceptos en ingles y su reformulacion en notacion de glosas.
- Capacidades generales heredadas del modelo base Qwen3-4B-Instruct-2507 (razonamiento, codigo, matematicas), aunque no se garantiza que se conserven tras el ajuste fino.
- Integracion como primera etapa de un pipeline de dos modelos para sintesis de animacion ASL.
- No se documenta soporte explicito de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de animacion ASL a partir de texto: el modelo produce glosas y marcadores no manuales que el renderizador ASLFlowPoseGenerator v2 convierte en movimiento de 123 puntos a 60 FPS, util para avatares de accesibilidad.
- Subtitulado accesible en tiempo real: dado un flujo de frases en ingles, generar programas ASL que alimenten un avatar firmante en pantallas de eventos o servicios publicos.
- Investigacion en traduccion automatica de lengua de signos: servir como modulo linguistico intermedio evaluable de forma aislada del renderizador.
- Prototipado de herramientas de ensenanza de ASL: convertir frases en glosas para mostrar la estructura linguistica subyacente a estudiantes.
- Generacion de contenido para simulaciones o videojuegos: producir secuencias de glosas que animen personajes firmantes sin captura de movimiento.
- Base para experimentos de post-entrenamiento: al estar entrenado con White Circle Halo y publicarse con licencia Apache 2.0, sirve como punto de partida reproducible para la competicion o para replicar el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 8 GB solo para pesos, mas overhead de activaciones y cache KV (tipicamente 10-12 GB en total para contexto moderado).
- En cuantizacion de 8 bits: aproximadamente 4-5 GB de VRAM; en 4 bits: alrededor de 2,5-3 GB.
- GPU recomendadas: A100, H100 o H200 para entrenamiento o lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF), transformers con PyTorch.
- Latencia y throughput: no disponibles. Como referencia, el renderizador asociado tarda unos 16 ms por clip, pero el tiempo de generacion de glosas de este modelo no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iamaakar/qwen3-4b-asl-lingo-sft | 4B | No disponible | ASL glosas + NMM | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Instruccion general | Apache 2.0 | Hugging Face |
| Modelos especializados en traduccion de lengua de signos | No disponible | No disponible | Traduccion signo-texto | Variable | No disponible |

La comparacion directa con alternativas de traduccion a glosas ASL no esta disponible en la informacion proporcionada; el unico comparable claro es el modelo base, del que este checkpoint hereda tamano y licencia pero difiere en proposito.

## Limitaciones y advertencias

- Modelo de proposito muy estrecho: su salida esta pensada para el renderizador ASLFlowPoseGenerator v2; fuera de ese pipeline su utilidad es limitada.
- Posible degradacion de las capacidades generales del modelo base tras el ajuste fino especializado.
- Riesgo de alucinacion en la generacion de glosas o marcadores no manuales incorrectos, sin garantia de correccion linguistica ASL.
- No se documentan sesgos conocidos, cobertura idiomatica ni evaluacion de calidad de las glosas.
- Longitud de contexto no especificada; conviene verificar el limite real antes de usarlo con entradas largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; solo 2 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion externa.
- Depende de un segundo modelo congelado no incluido en este repositorio para producir la animacion final.

## Enlaces

- Hugging Face: https://huggingface.co/iamaakar/qwen3-4b-asl-lingo-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/iamaakar/asl-lingo-sft-v1
