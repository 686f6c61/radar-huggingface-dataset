# MLVXN/Ouroboros-VSA-1.5B-RP

## Resumen

Ouroboros-VSA-1.5B-RP es un modelo de lenguaje de 1.500 millones de parametros (1.689.722.228 pesos completos segun los metadatos del Hub) desarrollado por MLVXN, especializado en generacion de roleplay en ingles. Su rasgo diferencial es que no emplea una arquitectura transformer convencional: combina capas de Vector Symbolic Architecture (VSA) con computacion hiperdimensional (HDC), inspiradas en los sistemas de memoria complementaria del cerebro, con atencion local de ventana deslizante.

El modelo se construye mediante un transplante de manifold desde Qwen/Qwen2.5-1.5B-Instruct y un entrenamiento en tres etapas (alineacion de organos VSA, destilacion end-to-end con fusion de prosa literaria y SFT anti-slop de roleplay multi-turno con contexto de 2048 tokens). Se entreno en una NVIDIA RTX PRO 6000 Blackwell de 102 GB.

Su relevancia actual es experimental: propone una alternativa a la atencion cuadratica mediante enlaces de fase compleja FHRR, regla delta con gating Householder y bancos de memoria episodica Kanerva SDM, con inferencia recurrente O(1). Los resultados publicados son modestos en benchmarks generales (HellaSwag 47,20%, PIQA 0,00%), lo que sugiere que el interes esta en la arquitectura y en el dominio de roleplay, no en capacidades generales de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida VSA/HDC: 21 capas Gated Delta-Engram (GDE) con enlace de fase compleja FHRR y regla delta Householder + 7 capas SWA-FHRR de atencion local RoPE (W=512) + 4 taps Kanerva SDM persistentes en HBM (4096 x 256 FP32) |
| Parametros totales | 1.689.722.228 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de entrenamiento de la etapa SFT); ventana local de 512 en las capas SWA |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); tamano del repo 3,4 GB |

## Arquitectura y entrenamiento

El nucleo del modelo son 21 capas Gated Delta-Engram (el 75% de la profundidad) que combinan bundling causal de n-gramas con Conv4, normalizacion L2 a hiperesfera unitaria, binding de fase compleja FHRR contenido-rol (role-filler) y una regla delta con gating Householder (beta_t en (0, 1.98)) resuelta por bloques de tamano C=64 mediante inversion WY con complemento de Schur recursivo de 6 niveles, lo que permite inferencia recurrente O(1). Las 7 capas restantes (25%, en las posiciones 3, 7, 11, 15, 19, 23 y 27) son capas SWA-FHRR con atencion RoPE de ventana deslizante W=512 y memoria de inferencia O(1) con ring-buffer fijo.

Ademas, el modelo integra 4 taps persistentes de Kanerva Sparse Distributed Memory en HBM (matrices de 4096 x 256 en FP32): un banco episodico de radio duro con resonancia suave y cero gather, con escrituras Delta-EMA condicionadas por sorpresa causal y una consolidacion periodica tipo "Ouroboros Sleep" que aplica ortogonalizacion por repulsion de Gram y renacimiento de slots muertos.

El entrenamiento consta de tres etapas: transplante de manifold desde Qwen/Qwen2.5-1.5B-Instruct, alineacion capa a capa de los organos VSA (etapa 1), destilacion end-to-end completa con fusion de prosa literaria (etapa 2) y SFT anti-slop de roleplay multi-turno con longitud de contexto L=2048 (etapa 3). No se detallan el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con enfasis en prosa literaria y roleplay multi-turno.
- Mantenimiento de personaje y coherencia narrativa en conversaciones extensas (hasta 2048 tokens de contexto de entrenamiento).
- Recuerdo episodico de un solo disparo (zero-grad 1-shot episodic recall) mediante los taps Kanerva SDM: el autor reporta una reduccion de error de 6,49b a 0,40b entre el primer y el segundo ejemplo, con una precision de tokens del 80,0%.
- Memoria de inferencia O(1) tanto en capas GDE como en las capas SWA con ring-buffer fijo.
- Capacidad de consolidacion de memoria fuera de linea ("Ouroboros Sleep Consolidation").
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Roleplay conversacional de personajes: el modelo fue entrenado especificamente con SFT anti-slop multi-turno y contexto de 2048 tokens, por lo que es adecuado para bots de personaje que deben mantener tono y coherencia durante decenas de turnos sin degradacion de estilo.
- Ficcion interactiva y narrativa ramificada: la fusion de prosa literaria en la etapa 2 de entrenamiento permite generar descripciones atmosfericas y dialogos con registro estilistico consistente, util en motores de aventuras conversacionales.
- Simulacion de interlocutores para pruebas de guion o doblaje: los ejemplos publicados (detective noir, tabernero de fantasia, IA orbital) muestran la capacidad de adoptar registros muy distintos, lo que sirve para generar material de prueba en pipelines de escritura.
- Investigacion en arquitecturas VSA/HDC: el modelo es un banco de pruebas reproducible para estudiar enlaces FHRR, reglas delta Householder y memoria SDM Kanerva frente a transformers equivalentes en tamano.
- Experimentos de memoria episodica de un solo disparo: los taps SDM permiten estudiar recall 1-shot sin gradientes, relevante para investigacion en memorias externas y agentes con recuerdo persistente.
- Despliegue en entornos con memoria acotada: la inferencia recurrente O(1) y el ring-buffer de 512 tokens en las capas SWA reducen el crecimiento de memoria con la longitud de contexto, lo que facilita servir sesiones largas en hardware modesto comparado con atencion completa.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| FineWeb-Edu held-out BPB | 0,8025 BPB (PPL 14,46) |
| HellaSwag (acc_norm) | 47,20% |
| ARC-Easy (acc_norm) | 52,40% |
| PIQA (acc_norm) | 0,00% |
| WinoGrande | 52,00% |
| LAMBADA OpenAI | 50,00% (PPL 14,65) |
| Zero-Grad 1-Shot Episodic Recall | Exp#1 6,49b -> Exp#2 0,40b (delta -6,08b, TokAcc 80,0%) |
| Multi-Turn Roleplay Rubric Grade | A+ (9,7/10) |

No se han publicado resultados comparativos frente a modelos de referencia en la informacion disponible. El valor de PIQA (0,00%) y los resultados cercanos al azar en WinoGrande y LAMBADA indican un rendimiento muy limitado en tareas de sentido comun y comprension general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1,69 mil millones de parametros, en FP16/BF16 los pesos ocupan aproximadamente 3,4 GB, a los que hay que sumar los 4 taps SDM en FP32 (4 x 4096 x 256 x 4 bytes, unos 16 MB) y el estado recurrente O(1); una estimacion razonable es de 4 a 6 GB en precision completa.
- GPU recomendadas: el autor entreno en NVIDIA RTX PRO 6000 Blackwell (102 GB), pero para inferencia el modelo cabe en GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) en FP16.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 8 GB o mas en FP16; en cuantizaciones de 4 bits cabria en GPUs de 6 GB, aunque no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser una arquitectura personalizada (GDE + SWA-FHRR + SDM) con codigo PyTorch propio, el despliegue requiere el repositorio del autor y no es compatible de forma directa con los motores estandar de inferencia.
- Latencia y throughput estimados: no disponibles. La inferencia recurrente O(1) sugiere coste constante por token en las capas GDE y SWA, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouroboros-VSA-1.5B-RP | 1,69B | 2048 | HellaSwag 47,20%; ARC-Easy 52,40%; PIQA 0,00% | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos de roleplay de ~1,5B (familia general) | ~1,5B | variable | No disponible en esta ficha | variable | Hugging Face |

La comparacion directa con Qwen2.5-1.5B-Instruct es pertinente porque el modelo parte de su manifold, pero no se han publicado metricas del modelo base en la informacion disponible para establecer una comparacion cuantitativa. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento general muy bajo: PIQA 0,00%, WinoGrande 52,00% y LAMBADA 50,00% estan en el nivel de azar, lo que desaconseja su uso para tareas de razonamiento, sentido comun o comprension lectora.
- Solo ingles: la model card declara unicamente el idioma en; no hay evidencia de capacidades multilingues.
- Contexto limitado a 2048 tokens de entrenamiento, muy por debajo de los modelos actuales de su tamano (Qwen2.5-1.5B-Instruct soporta 32.768).
- Riesgo de alucinacion no evaluado; los benchmarks publicados no incluyen metricas de factualidad ni de calibracion.
- Sesgos conocidos: no se documentan analisis de sesgos; al estar entrenado con datos de roleplay y prosa literaria, es probable que reproduzca estereotipos de genero y narrativos presentes en ese corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen2.5-1.5B-Instruct, cuya licencia tambien es Apache 2.0; conviene verificar el cumplimiento de ambas.
- Compatibilidad de despliegue: la arquitectura personalizada (GDE, FHRR, SDM) no es compatible con los motores de inferencia estandar (vLLM, llama.cpp, TGI), lo que limita su uso en produccion.
- Madurez: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, sin evidencia de uso comunitario ni mantenimiento.
- Los ejemplos de roleplay de la model card estan puntuados por el propio autor con una rubrica; no son evaluaciones independientes.
- El modelo no documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para pipelines automatizados que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/MLVXN/Ouroboros-VSA-1.5B-RP
- Modelo base del transplante de manifold: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
