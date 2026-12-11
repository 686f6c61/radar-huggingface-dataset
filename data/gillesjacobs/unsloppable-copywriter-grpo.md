# GillesJacobs/Unsloppable-Copywriter-GRPO

## Resumen

Unsloppable Copywriter es un ajuste fino del modelo thinkingmachines/Inkling-2-Mini orientado a la generacion de textos (copy publicitario, relatos y respuestas a briefs) que eviten ser detectados como escritos por una maquina. Lo desarrolla GillesJacobs como participacion en la White Circle Halo Competition, en la pista de post-entrenamiento `ft-inkling`, y se distribuye con licencia Apache 2.0. El modelo aborda un problema concreto: el texto marcado como generado por IA puede ser penalizado por lectores, editores y sistemas de ranking, por lo que un redactor que pase los detectores sin perder calidad tiene valor comercial.

Tecnicamente es un transformer (Inkling-2-Mini) afinado en dos etapas mediante adaptadores LoRA sobre las proyecciones de atencion (`q`, `k`, `v`, `o` y el sesgo de posicion relativa), manteniendo congelados los expertos. La etapa 1 aplica DPO sigmoide sobre pares de escritura humana frente a escritura de Llama o Gemma; la etapa 2 aplica GRPO en linea contra el detector GPTTrace. El checkpoint liberado en este repositorio corresponde a la etapa 2 (GRPO), mientras que el checkpoint juzgado en la competicion es el de la etapa 1 (DPO).

La relevancia actual radica en su enfoque de alineacion contra detectores de texto IA, un area poco explorada en modelos abiertos. Segun la model card, la etapa 1 eleva la tasa de respuestas que pasan dos detectores no vistos del 79,8 % al 96,7 %, mientras que la etapa 2 la reduce al 89,6 %, aunque mejora el paso frente a su propio detector de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: thinkingmachines/Inkling-2-Mini) con adaptadores LoRA en proyecciones de atencion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y MXFP8 (pesos de la release con adaptadores fusionados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer con expertos (la model card menciona "expertos congelados", lo que sugiere una arquitectura MoE, aunque el numero de parametros y expertos no se detalla). El ajuste se realiza con la herramienta Halo en dos etapas. La etapa 1 entrena un adaptador LoRA (r16, learning rate 8e-6, beta 0,1, una epoca, 875 pasos) con DPO sigmoide sobre 7.000 pares de Pedrotti et al. (2025): para cada titular de noticia se prefiere el articulo escrito por un humano frente al generado por Llama o Gemma. No se usa ningun detector en la funcion de perdida.

La etapa 2 aplica GRPO en linea con TRL (LoRA r32, alpha 64, learning rate 1e-4, peso KL 0,04, 8 muestras por brief, 512 pasos) sobre 528 briefs: 226 premisas de relato, 160 prompts de RAID y 142 peticiones de copy de dos datasets publicos de marketing. La recompensa es un log-sigmoide del margen de GPTTrace que deja de crecer por debajo de 8,0, con penalizaciones por respuestas demasiado cortas o largas, repeticion o perdida de vocabulario. La perdida se promedia por tokens como en DAPO y las recompensas no se dividen por su dispersion, siguiendo la recomendacion de Dr. GRPO. Cada checkpoint liberado fusiona sus adaptadores en los pesos NVFP4/MXFP8 de la release, de modo que vLLM lo sirve igual que Inkling-2-Mini.

## Capacidades

- Generacion de texto creativo y narrativo a partir de premisas de relato.
- Redaccion de copy publicitario y respuesta a briefs de marketing.
- Escritura que evita la deteccion por clasificadores de texto IA (DeBERTa-ConPara y Binoculars) en la mayoria de casos.
- Seguimiento de instrucciones con formato estricto (IFEval: 478 de 541 tras la etapa 2, frente a 476 del modelo base).
- Generacion multilingue: no disponible (no se documentan idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Redaccion de copy web para SEO y motores de respuesta IA: el modelo genera textos que pasan detectores de contenido maquina en el 89,6 % de los casos (etapa 2) o el 96,7 % (etapa 1), lo que reduce el riesgo de penalizacion por parte de editores y sistemas de ranking.
- Generacion de relatos cortos a partir de premisas: entrenado especificamente con premisas de WritingPrompts, produce narrativa de unas 525 palabras de mediana que pasa los detectores en la mayoria de los casos.
- Produccion de contenido editorial con voz humana: util para agencias que necesitan volumen de articulos sin que el estilo delate la automatizacion.
- Respuesta a briefs de marketing: acepta peticiones de copy estructuradas y genera variantes; conviene revisar manualmente porque el paso por GPTTrace en copywriting es bajo (1 de 64 en la etapa 2).
- Generacion de contenido para plataformas que penalizan texto IA: el modelo esta optimizado contra detectores concretos, aunque la eficacia depende de la tipografia (comillas rizadas, guiones, markdown) y del detector concreto.
- Evaluacion y auditoria de detectores de texto IA: sirve como generador adversarial para probar la robustez de clasificadores propios.
- Prototipado de asistentes de escritura con control de estilo: la base Inkling-2-Mini permite integrarlo en pipelines de generacion con vLLM.

## Benchmarks y rendimiento

Resultados sobre 300 premisas no vistas de WritingPrompts, 900 respuestas por escritor, en una RTX PRO 6000. Una respuesta pasa si esta terminada y ninguno de los dos detectores la marca al corte del 5 % de falsos positivos humanos.

| Escritor | Pasa ambos detectores | ConPara | Binoculars | Critico (1-10) | Terminadas | Palabras medianas |
|---|---:|---:|---:|---:|---:|---:|
| Inkling-2-Mini | 718/900 (79,8 %) | 37 | 165 | 9,28 | 890 | 574 |
| Etapa 1, DPO (juzgada) | 870/900 (96,7 %) | 2 | 25 | 9,27 | 898 | 531 |
| Etapa 2, GRPO (demo) | 806/900 (89,6 %) | 10 | 87 | 9,29 | 896 | 525 |

La etapa 1 mejora la tasa de paso en +16,9 puntos (intervalo del 95 %: +13,8 a +19,9). La etapa 2 la reduce 7,1 puntos respecto a la etapa 1 (intervalo: 4,8 a 9,6). IFEval (exactitud estricta, greedy): 476/541 en Inkling-2-Mini, 475 tras la etapa 1 y 478 tras la etapa 2.

Rendimiento de la etapa 2 frente a su propio detector (GPTTrace, margen 9,28, 48 briefs con cuatro respuestas cada uno):

| Tipo de brief | Etapa 1 | Etapa 2 |
|---|---:|---:|
| Premisa de relato | 1/64 | 16/64 |
| Prompt RAID | 1/64 | 6/64 |
| Brief de copywriting | 0/64 | 1/64 |

La mejora global en GPTTrace es de +10,9 puntos (intervalo: 5,2 a 17,7), por debajo del umbral de 20 puntos fijado por el protocolo del autor, por lo que no lo supera. La ganancia depende de la tipografia: con comillas rizadas, guiones y markdown normalizados a ASCII plano, ninguna respuesta de relato pasa. En copywriting, 14 de 240 respuestas de la etapa 2 pasan GPTTrace frente a 4 de 240 de Inkling-2-Mini; con tipografia normalizada, 4 frente a 4.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 19,6 GB en safetensors, lo que sugiere que la inferencia en precision completa requiere al menos 24-40 GB de VRAM segun el formato.
- GPU recomendadas: los benchmarks se ejecutaron en una RTX PRO 6000; por tamano del repo, una A100 de 40 GB o H100 son opciones seguras.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) solo con cuantizacion agresiva, aunque no se documenta; no confirmado.
- Opciones de despliegue: vLLM (soporte nativo segun la model card, con pesos NVFP4/MXFP8), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia documentado es su modelo base:

| Modelo | Parametros | Contexto | Pasa ambos detectores | Licencia |
|---|---|---|---|---|
| Unsloppable Copywriter (etapa 2) | no disponible | no disponible | 89,6 % | Apache 2.0 |
| Unsloppable Copywriter (etapa 1) | no disponible | no disponible | 96,7 % | Apache 2.0 |
| Inkling-2-Mini (base) | no disponible | no disponible | 79,8 % | no disponible |

## Limitaciones y advertencias

- La etapa 2 (checkpoint de este repositorio) rinde peor que la etapa 1 frente a los detectores no vistos: 89,6 % frente a 96,7 %. Para produccion conviene evaluar la etapa 1.
- La evasion de detectores depende de la tipografia: con comillas rizadas, guiones y markdown normalizados a ASCII, ninguna respuesta de relato pasa GPTTrace.
- El rendimiento en copywriting es bajo: solo 1 de 64 briefs pasa GPTTrace en la etapa 2.
- Riesgo de alucinacion y sesgos: no documentado, pero inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo.
- Idiomas soportados no documentados; el entrenamiento se basa en datasets en ingles (WritingPrompts, RAID, marketing prompts), por lo que el rendimiento en castellano es incierto.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales sobre el modelo base.
- El uso de tecnicas de evasion de detectores puede entrar en conflicto con politicas de plataformas o normativas de transparencia sobre contenido generado por IA; evaluar el contexto legal antes de desplegar.
- No se documentan capacidades de tool calling, agentes ni vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GillesJacobs/Unsloppable-Copywriter-GRPO
- Checkpoint etapa 1 (juzgado): https://huggingface.co/GillesJacobs/Unsloppable-Copywriter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta Halo: https://github.com/whitecircle/halo
- Paper DPO (Rafailov et al., 2023): https://arxiv.org/abs/2305.18290
- Paper GRPO (Shao et al., 2024): https://arxiv.org/abs/2402.03300
- Paper LoRA (Hu et al., 2022): https://arxiv.org/abs/2106.09685
- Paper DAPO (Yu et al., 2025): https://arxiv.org/abs/2503.14476
- Paper Dr. GRPO (Liu et al., 2025): https://arxiv.org/abs/2503.20783
- Paper IFEval (Zhou et al., 2023): https://arxiv.org/abs/2311.07911
- Paper referenciado en tags (arxiv:2609.22221): https://arxiv.org/abs/2609.22221
