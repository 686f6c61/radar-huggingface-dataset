# BH-Language-AI/lumi-vl-8b-cua-dpo

## Resumen

lumi-vl-8b-cua-dpo es un adaptador LoRA experimental de tipo DPO (Direct Preference Optimization) publicado por BH-Language-AI sobre el modelo multimodal Qwen/Qwen3.5-9B. Su proposito no es otro que el de realizar "GUI grounding": dado un texto de instruccion y una captura de pantalla, el modelo localiza el elemento de interfaz sobre el que hay que actuar (botones, campos, iconos, enlaces). El adaptador se ha entrenado con 274 pares de preferencia construidos a partir de casos dificiles del benchmark ScreenSpot-Pro, tomando como respuesta elegida el ground truth y como respuesta rechazada los fallos del modelo.

El modelo base, Qwen3.5-9B, tiene 9,41 B parametros, 32 capas, dimension oculta de 4096 y una ventana de contexto de 262 000 tokens, con soporte de vision y texto. El adaptador ocupa 0,5 GB y el repo se creo el 23 de noviembre de 2026. Con este adaptador se reporta un 60,0 % de acierto (72 sobre 120 muestras a 4 MP), cifra que el propio autor califica como insuficiente y que enmarca como experimento para reproducibilidad, ya que la version recomendada para produccion es la etapa 2 sin DPO (64,5 % sobre 400 muestras) y el mejor resultado global se alcanza con una cascada de tres modelos publicada aparte.

La relevancia de esta ficha es doble: documenta una linea de investigacion practica sobre computer use agents, y sirve de aviso tecnico de que un DPO sobre etiquetas de benchmark no mejora a la etapa previa. El repo se mantiene sobre todo como evidencia reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto), adaptador LoRA DPO sobre Qwen/Qwen3.5-9B |
| Parametros totales | 9,41 B en el modelo base; el adaptador LoRA ocupa 0,5 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 000 tokens (heredado del modelo base) |
| Tipos de cuantizacion | no disponible en el repo; el base admite bf16 ≈ 18,8 GB y cuantizaciones GGUF en el release merged |
| Idiomas soportados | no disponibles en la model card (el tag de idioma figura como no disponible) |
| Licencia | Apache-2.0 (adaptador sobre base Apache-2.0) |
| Formato de pesos | safetensors y PEFT (LoRA); no incluye GGUF ni pesos combinados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer multimodal de 32 capas con dimension oculta 4096 y ventana de 262 000 tokens. El entrenamiento es una Preference Optimization por DPO con beta 0,1, learning rate 5e-6 y 137 pasos, sobre 274 pares en los que la respuesta elegida es la anotacion ground truth y la rechazada un fallo del modelo anterior. No se documenta composicion del dataset ni uso de RLHF, ni se da el numero de tokens vistos.

El autor reporta de forma explicita que el DPO sobre un conjunto pequeno de etiquetas de benchmark no ayuda. La cadena de etapas publicada es: base 2,5 %, etapa 1 39 %, etapa 2 a 2 MP 51,25 % y etapa 2 a 4 MP 64,5 %. Este adaptador se situa en 60,0 % sobre la submuestra de 120 casos a 4 MP, por debajo de la etapa 2, lo cual confirma el limite del enfoque. La evaluacion se hace con un scorer propio que exige que la coordenada predicha caiga estrictamente dentro de la caja delimitadora, sin tolerancia.

## Capacidades

- Localizacion de elementos de interfaz (GUI grounding) a partir de texto y una captura de pantalla, en resolucion nativa y a 4 MP.
- Discriminacion especialmente afinada en elementos de tipo texto: 76,05 % en el conjunto de texto frente al 46,36 % en iconos, segun la medicion independiente de la model card.
- Generacion de texto multimodal (pipeline image-text-to-text) heredada de Qwen3.5-9B.
- Entrada multiimagen y conversacional a traves del chat template del modelo base.
- No se documentan soporte de tool calling, planificacion de agentes de multiples pasos, audio ni un modo de razonamiento explicitamente entrenado en este adaptador.

## Casos de uso

- Automatizacion de escritorio y navegacion web con agentes CUA: el adaptador convierte una instruccion como "pulsa el boton de confirmar" en coordenadas sobre la captura. Su acierto alto en texto (76 %) lo hace adecuado para flujos dominados por etiquetas y menús.
- Generacion de datos de entrenamiento para etapas posteriores: al evaluarse sobre casos duros, los fallos pueden etiquetarse como negativos y reutilizarse para nueva DPO o para pipeline de preferencia.
- Investigacion sobre effective DPO y sobre curvas de aprendizaje con preferencias sinteticas: el repo documenta hiperparametros (beta, lr, pasos) y los resultados por etapa, util para replicar la conclusion negativa.
- Auditoria de riesgos de computer use agents: sirve para comprobar en que categorias de interfaz falla el grounding antes de autorizar un agent en produccion.
- Evaluacion comparativa de modelos de grounding en infraestructura propia: el scorer por caja estricta y el repositorio cua permiten ejecutar el benchmark sobre el adaptador y sobre alternativas.
- Reproducibilidad de experimentos publicados: dado que el DPO no mejora, este repo es el punto de referencia para verificar el techo de la etapa 2 con 274 pares extra.

## Benchmarks y rendimiento

| Benchmark y configuracion | Resultado |
|---|---|
| ScreenSpot-Pro, submuestra 120 items a 4 MP | 60,0 % (72/120) — resultado del propio modelo |
| ScreenSpot-Pro completo, 1.581 items, resolucion nativa | 64,71 % (1.023/1.581) |
| ScreenSpot-Pro, subconjunto de texto (977 items) | 76,05 % (743/977) |
| ScreenSpot-Pro, subconjunto de iconos (604 items) | 46,36 % (280/604) |
| ScreenSpot-Pro, 400 items a 4 MP | 64,25 % (257/400) frente a 64,5 % (258/400) declarado |
| Modelo base sin adaptar | 2,5 % |
| Etapa 1 | 39 % |
| Etapa 2 a 2 MP | 51,25 % |
| Etapa 2 a 4 MP (modelo recomendado para produccion) | 64,5 % |
| Cascada de tres modelos (27B + Indeed-UI-32B + KV-Ground-8B) | 85,71 % (1.355/1.581) |

Criterio de evaluacion: el punto predicho debe estar estrictamente dentro de la caja delimitadora, sin margen de tolerancia. Las predicciones por item estan publicadas en el repo gama-cascade-sspro.

## Requisitos de hardware

- El repo solo contiene el adaptador de 0,5 GB; la inferencia necesita descargar Qwen3.5-9B completo (9,41 B parametros, en bf16 aproximadamente 18,8 GB de VRAM).
- Con cuantizacion de 8 bits se puede acercar a los 10-12 GB; en 4 bits, en torno a 6-8 GB, aunque la model card no publica tablas de cuantizacion especificas del adaptador.
- Cabe en GPU de consumo: RTX 4090 de 24 GB admite bf16; RTX 4080, 4070 Ti y 3090 con cuantizacion. La resolucion 4 MP de las capturas incrementa la memoria de activaciones y debe presupuestarse.
- GPU recomendadas para produccion: A100 80 GB, H100 o L40S, por el coste del encoder de vision y el contexto largo.
- Despliegue: el codigo de la model card usa transformers con AutoModelForCausalLM y PEFT; para servir, conviene usar el release combinado BH-Language-AI/lumi-vl-8b-cua-merged, compatible con vLLM, TGI o llama.cpp si se convierte a GGUF.
- No se publican latencias ni throughput medidos para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado ScreenSpot-Pro | Licencia | Estado |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-dpo (este modelo) | 9,41 B base + LoRA | 262 000 tokens | 60,0 % (120 a 4 MP) | Apache-2.0 | Experimental, sustituido |
| lumi-vl-8b-cua (etapa 2) | 9,41 B base + LoRA | 262 000 tokens | 64,5 % (400 a 4 MP) | Apache-2.0 | Produccion, segun la card |
| GAMA-Cascade (3 modelos) | 27B + Indeed-UI-32B + KV-Ground-8B | no disponible | 85,71 % (1.581) | no disponible | Publicado aparte |
| Obviously Qwen3.5-9B sin adaptar | 9,41 B | 262 000 tokens | 2,5 % | Apache-2.0 | Base |

Comparacion centrada en la linea del propio autor; no se dispone de modelos de grounding comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- Experimentado y sustituido: la model card indica que no se recomienda para produccion y que se conserva solo por reproducibilidad.
- El DPO con 274 pares reduce el acierto frente a la etapa 2 (60,0 % frente a 64,5 % en submuestras), por lo que no conviene desplegarlo.
- Desequilibrio entre texto e icono: 76,05 % frente a 46,36 %; no es fiable en interfaces con iconos sin etiqueta.
- Repo incompleto para inferencia directa: solo contiene el adaptador, sin pesos combinados ni GGUF; requiere el modelo base Qwen3.5-9B y respetar su version de tokenizer (la card menciona una correccion de tokenizer el 5 de diciembre de 2026).
- Cumplimiento de la caja de verdad muy estricto: el scorer no ofrece margen, de modo que un error de un pixel puede contar como fallo; hay que reproducir el mismo protocolo al comparar.
- Riesgo de sobreajuste a las etiquetas de ScreenSpot-Pro: el autor lo atribuye al bajo rendimiento del DPO en su propio conjunto.
- Los mirrors en GitCode o CSDN no se actualizan y pueden contener versiones antiguas de la model card y del tokenizer.
- Idiomas soportados no declarados; las pruebas de la card usan instrucciones en servio y no hay garantia de comportamiento en castellano.
- Licencia Apache-2.0 heredada del modelo base; debe verificarse el cumplimiento de los terminos de Qwen3.5-9B si se redistribuye la obra combinada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-dpo
- Release combinado: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Linea de etapa 2 (produccion): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada de tres modelos: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones por item (nativo 1.581): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones por item (400 a 4 MP): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- DOI del benchmark: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
- Repositorio cua: https://github.com/gamai-io/cua
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
