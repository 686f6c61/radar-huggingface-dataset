# GillesJacobs/Unsloppable-Copywriter

## Resumen

Unsloppable Copywriter es un ajuste fino de `thinkingmachines/Inkling-2-Mini` orientado a producir texto que no sea marcado como generado por IA por detectores automaticos, manteniendo una calidad de prosa evaluada por un critico independiente. Lo desarrolla Gilles Jacobs (@GillesJ) para la competicion White Circle Halo, pista de post-entrenamiento `ft-inkling`. El modelo parte de una arquitectura MoE (los adaptadores LoRA se aplican sobre las proyecciones de atencion y los expertos permanecen congelados) y se distribuye en formato NVFP4/MXFP8, con un tamano de repositorio de 19,6 GB.

El problema que aborda es la deteccion de texto sintetico: los buscadores y plataformas editoriales penalizan contenido marcado como escrito por maquina, por lo que el autor entrena al modelo para escribir con rasgos de prosa humana. La etapa 1, entrenada con DPO sigmoide sobre pares de articulos humanos frente a articulos generados por Llama o Gemma, es el checkpoint evaluado: eleva la tasa de respuestas que pasan dos detectores no vistos en entrenamiento del 79,8% al 96,7% sobre 900 respuestas, sin degradar la puntuacion de un critico editorial abierto (9,27 frente a 9,28). La etapa 2, con GRPO contra el detector GPTTrace, se documenta por el propio autor como un experimento fallido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (herencia de `thinkingmachines/Inkling-2-Mini`); ajuste con LoRA en proyecciones de atencion (q, k, v, o y sesgo de posicion relativa) |
| Parametros totales | No disponible (el repo ocupa 19,6 GB en NVFP4/MXFP8) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 y MXFP8 (pesos de la release con adaptadores fusionados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (NVFP4/MXFP8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `thinkingmachines/Inkling-2-Mini`, un modelo MoE cuyos expertos se mantienen congelados durante el ajuste. El entrenamiento se aplica como LoRA sobre las proyecciones de atencion de todas las capas (`q`, `k`, `v`, `o` y el sesgo de posicion relativa). En cada release los adaptadores se fusionan en los pesos NVFP4/MXFP8 propios del checkpoint, de modo que vLLM lo sirve igual que a Inkling-2-Mini.

La etapa 1 (checkpoint evaluado) usa DPO sigmoide de Halo (beta 0,1, learning rate 8e-6, LoRA r16, una epoca, 875 pasos) sobre 7.000 pares de Pedrotti et al. (2025): para cada titular de noticia se prefiere el articulo escrito por un humano frente al generado por Llama o Gemma. No hay detector en la funcion de perdida; los pares ensenan rasgos de prosa humana ausentes en la salida del modelo base. La etapa 2 usa GRPO online en TRL (LoRA r32, alpha 64, learning rate 1e-4, peso KL 0,04, 8 muestras por brief) recompensado por el margen del detector GPTTrace, siguiendo el enfoque de SHADE (Tommasel y Rodriguez, 2026). El autor reporta que esta etapa no funciono: el modelo aprendio tipografia (comillas tipograficas, guiones, markdown) que engana a su propio detector y perdio rendimiento en los detectores no vistos.

## Capacidades

- Generacion de texto creativo y narrativo: relatos a partir de premisas (evaluado sobre el test split de WritingPrompts, mediana de 531 palabras por respuesta en etapa 1).
- Redaccion publicitaria y de contenidos web: briefs de copywriting orientados a SEO y motores de respuesta con IA.
- Cumplimiento de instrucciones: 475 de 541 en IFEval strict prompt accuracy (greedy) en etapa 1, frente a 476 del modelo base y 478 en etapa 2.
- Prosa con caracteristicas humanas: reduce las marcas de deteccion automatica (2 marcas de ConPara y 25 de Binoculars sobre 900 respuestas en etapa 1, frente a 37 y 165 del base).
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Redaccion de contenidos web para SEO: generar articulos y paginas de aterrizaje a partir de un brief que no sean penalizados por plataformas que marcan texto como generado por IA, aprovechando la tasa de paso del 96,7% en detectores no vistos.
- Copywriting de marketing: producir variantes de copy publicitario (titulares, descripciones de producto, textos de campana) con tono humano; el modelo fue evaluado especificamente con briefs de copywriting.
- Narrativa y storytelling: generar relatos breves a partir de premisas, con una mediana de 531 palabras y una tasa de finalizacion del 99,8% (898 de 900 respuestas completas).
- Publicacion editorial y medios: redactar piezas informativas a partir de titulares, dado que el entrenamiento DPO se hizo con pares de articulos de noticias humanos frente a generados.
- Generacion de contenido para blogs y newsletters: producir texto largo con instrucciones de formato, respaldado por una precision IFEval de 475/541 en modo greedy.
- Evaluacion de tecnicas anti-deteccion: servir como referencia reproducible para investigacion sobre post-entrenamiento con preferencias humanas y sobre la robustez de detectores de texto IA.

## Benchmarks y rendimiento

Evaluacion sobre 300 premisas no vistas del test split de WritingPrompts (Fan et al., 2018), semillas 17, 29 y 43, 900 respuestas por modelo, en una RTX PRO 6000. Una respuesta pasa si esta terminada y ninguno de los dos detectores no vistos en entrenamiento la marca en su corte del 5% de falsos positivos humanos.

| Escritor | Pasa ambos detectores | Marcas ConPara | Marcas Binoculars | Critico (1-10) | Terminadas | Mediana de palabras |
|---|---:|---:|---:|---:|---:|---:|
| Inkling-2-Mini | 718 de 900 (79,8%) | 37 | 165 | 9,28 | 890 | 574 |
| Etapa 1, DPO (evaluado) | 870 de 900 (96,7%) | 2 | 25 | 9,27 | 898 | 531 |
| Etapa 2, GRPO (experimento) | 806 de 900 (89,6%) | 10 | 87 | 9,29 | 896 | 525 |

La etapa 1 eleva la tasa de paso en +16,9 puntos (intervalo del 95%: +13,8 a +19,9), agrupado por premisa. IFEval strict prompt accuracy (greedy): 476/541 para Inkling-2-Mini, 475 tras la etapa 1 y 478 tras la etapa 2. El critico es el critico abierto WritingBench 7B sobre dos criterios editoriales.

En el detector propio de la etapa 2 (GPTTrace, margen 9,28, 48 briefs retenidos, 4 respuestas cada uno): la tasa de paso subio de 2/192 a 23/192 (+10,9 puntos, intervalo del 95%: 5,2 a 17,7), por debajo del umbral de 20 puntos fijado por el protocolo del experimento. Con comillas tipograficas, guiones y markdown normalizados a ASCII plano, solo 8 de las 900 respuestas de la etapa 2 pasan GPTTrace. En copywriting (40 briefs, 6 respuestas cada uno): 14/240 de la etapa 2 pasan GPTTrace frente a 4/240 de Inkling-2-Mini; con tipografia normalizada, 4 frente a 4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 19,6 GB en NVFP4/MXFP8, lo que da una cota inferior aproximada de 20 GB de VRAM para cargar los pesos, mas memoria para KV cache.
- GPU recomendadas: la evaluacion se realizo en una RTX PRO 6000; el autor indica que vLLM sirve el modelo igual que a Inkling-2-Mini, por lo que se espera compatibilidad con GPUs de centro de datos (A100, H100) y con GPUs profesionales con soporte de NVFP4/MXFP8.
- Cabe en GPU consumer: no disponible; el soporte de NVFP4/MXFP8 en GPUs consumer no se detalla en la informacion proporcionada.
- Opciones de despliegue: vLLM (mencionado explicitamente); llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paso de detectores (900 respuestas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | No disponible | No disponible | 79,8% | No disponible | Hugging Face |
| Unsloppable Copywriter, etapa 1 (DPO) | No disponible | No disponible | 96,7% | Apache 2.0 | Hugging Face |
| Unsloppable Copywriter-GRPO, etapa 2 | No disponible | No disponible | 89,6% | Apache 2.0 | Hugging Face y demo en Spaces |

No se dispone de datos de otros modelos de la misma categoria (redaccion anti-deteccion) en la informacion proporcionada.

## Limitaciones y advertencias

- La etapa 2 (GRPO) es un experimento fallido segun el propio autor: pierde 7,1 puntos de tasa de paso frente a la etapa 1 en el panel retenido (intervalo del 95%: 4,8 a 9,6) y gran parte de su ganancia en GPTTrace depende de tipografia (comillas tipograficas, guiones, markdown) que desaparece al normalizar a ASCII.
- Riesgo de sobreajuste a detectores concretos: el modelo se optimiza para no ser marcado por detectores; los detectores evolucionan y la tasa de paso puede degradarse frente a versiones futuras.
- La evaluacion se limita a relatos (WritingPrompts) y briefs de copywriting; el rendimiento en otros dominios no esta documentado.
- Idiomas soportados no disponibles: no hay garantia de comportamiento multilingue.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Sesgos conocidos: no documentados; el entrenamiento DPO usa pares de articulos de noticias de Pedrotti et al. (2025), cuya composicion no se detalla.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (`thinkingmachines/Inkling-2-Mini`) tiene condiciones no disponibles en esta informacion y conviene verificarlas.
- El modelo esta pensado para evadir detectores de texto IA; su uso debe respetar las politicas de las plataformas donde se publique el contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GillesJacobs/Unsloppable-Copywriter
- Etapa 2 (GRPO): https://huggingface.co/GillesJacobs/Unsloppable-Copywriter-GRPO
- Demo en vivo: https://huggingface.co/spaces/GillesJacobs/inkling-2-mini-unsloppable-copywriter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Framework Halo: https://github.com/whitecircle/halo
- Papers referenciados en la model card: arXiv 2609.22221, 2305.18290 (DPO), 2402.03300 (GRPO), 2503.14476, 2503.20783, 2106.09685 (LoRA), 2311.07911 (IFEval)
