# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc

## Resumen

semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario dimitarpg13 dentro de la familia semsimula. Se trata de un modelo no-transformer, de 77,2 millones de parametros, construido sobre un formalismo de mecanica lagrangiana: las fuerzas que actuan sobre los estados de los tokens son gradientes exactos de un potencial escalar, lo que mantiene la conservatividad del sistema. El modelo integra el paso de capa CfC/BAOAB y anade un "campo de intercambio" (exchange field) con proyecciones query/key/value por cabeza, inspirado en la atencion pero con pesos de enrutamiento fijados respecto al estado movido.

El modelo es la variante XRB-F: campo de intercambio endurecido (queries y keys normalizadas, escala limitada a 100, clip de gradiente de 0,3) sin lectura de registros (register read). Se entrena sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos x 32 x 512), identico al de los demas modelos de la escalera de ablacion. Su relevancia es puramente de investigacion: sirve como instrumento de medida para estudiar mecanismos tipo atencion en modelos conservativos, no como arquitectura propuesta para produccion.

La perplexidad de validacion asentada es 54,27 (media de las tres ultimas evaluaciones de 500 pasos a bloque 512), lo que supone una mejora del 6,0% frente al modelo conservativo base sin campo (F3.1, 57,76) pero queda un 9,0% por encima del brazo gpt2-matched (49,81).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo de lenguaje conservativo con potencial escalar Vθ, potencial de pares Vφ, canales de contexto ξ, paso de capa CfC/BAOAB y campo de intercambio tipo atencion (8 cabezas de ancho 48) |
| Parametros totales | 77,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento/evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; tamano del repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un modelo de lenguaje conservativo ("fully-conservative") en el que cada fuerza aplicada a los estados de los tokens es el gradiente exacto de un potencial escalar. La base es F3.1, que combina un potencial aprendido Vθ, un potencial de pares Vφ y canales de contexto ξ, integrados mediante un paso de capa CfC/BAOAB. Sobre esa base se anade un campo de intercambio que, en cada capa, ejerce una fuerza sobre cada token proveniente de los tokens anteriores: proyecciones por cabeza de query, key y value (8 cabezas de ancho 48), pesos de enrutamiento calculados como el coseno de query y key multiplicado por una escala aprendida por cabeza, y una matriz de readout de vuelta al estado. Los pesos de enrutamiento se mantienen fijos respecto al estado que se mueve, de modo que la fuerza sigue siendo gradiente exacto de un potencial y el modelo permanece conservativo. El endurecimiento del enrutamiento incluye queries y keys normalizadas, escala limitada a 100 y clip de gradiente de 0,3; las escalas aprendidas por cabeza quedaron entre 11,7 y 21,4, ninguna cerca del limite.

El entrenamiento usa OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos x 32 x 512), el mismo corpus, tokenizador y lotes de validacion que el resto de modelos de la escalera. No se menciona RLHF ni DPO. Los 32 registros se construyen y escriben y existe un termino de repulsion entre ellos (coeficiente 0,05) durante el entrenamiento, pero nada los lee hacia los tokens, por lo que no afectan a la prediccion. El modelo se pre-registro con seis predicciones fijadas antes del primer paso de entrenamiento, todas cumplidas. La salud del entrenamiento reporta 0 activaciones de watchdog, 0 picos, 11,1% de clip-hit (72 de 650 pasos registrados, norma maxima 1,24, entre los pasos 11.600 y 27.950), una sesion de Colab, ejecucion limpia y 1,60 s/paso (14,5 horas). El monitor de fugas SCAF fue CLEAN en las siete auditorias (5k a 30k, 32,5k), con perturbacion futura exactamente 0 y leak tax <= 8,4e-5.

## Capacidades

- Generacion de texto en ingles mediante pipeline text-generation.
- Modelado de lenguaje autorregresivo con contexto de 512 tokens.
- Mecanismo tipo atencion conservativo (campo de intercambio) con enrutamiento por coseno de query y key.
- Instrumento de investigacion para ablacion de mecanismos: permite comparar rutas de atencion (campo de intercambio frente a registros) con presupuesto de tokens igualado.
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Investigacion sobre mecanismos de atencion en modelos no-transformer: el modelo sirve para medir el efecto aislado del campo de intercambio frente al modelo base F3.1, con presupuesto de tokens identico, lo que permite atribuir diferencias de perplexidad al mecanismo y no al entrenamiento.
- Ablacion controlada de rutas de informacion: al completar la comparacion 2x2 entre campo de intercambio y lectura de registros, permite estudiar si ambas rutas son sustitutivas o complementarias (el resultado reportado es que el campo anade solo un 0,4% junto a los registros).
- Estudio de conservatividad en modelos de lenguaje: al mantener cada fuerza como gradiente exacto de un potencial, es adecuado para experimentos sobre estabilidad, energia y dinamica lagrangiana en redes de lenguaje.
- Validacion de pre-registro cientifico: el modelo forma parte de un estudio con seis predicciones fijadas antes del entrenamiento, util para replicar metodologia de investigacion reproducible.
- Analisis de costes de eliminacion (removal cost): permite medir cuanto empeora la perdida al eliminar el campo en posiciones novedosas (1,16 nats) y en posiciones de induccion (2,61 nats), util para caracterizar que informacion transporta cada ruta.
- Docencia y divulgacion sobre arquitecturas alternativas: como ejemplo concreto de modelo de lenguaje no-transformer con formalismo fisico, con pesos publicados y licencia permisiva para uso academico.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplexity (bloque 512, asentada) | OpenWebText | validation | 54,27 |

Comparativa interna de la escalera de ablacion (todos con 532.480.000 tokens de entrenamiento):

| Modelo | PPL asentada | Este modelo frente a el | Frente a GPT-2 | Parametros |
|---|---:|---:|---:|---:|
| Este modelo (XRB-F: campo de intercambio, sin lectura de registros) | 54,27 | - | 1,090x | 77,2 M |
| G3' (este modelo con ruta de registros) | 52,90 | +2,6% | 1,062x | 77,4 M |
| G2 (ruta de registros en lugar del campo) | 53,12 | +2,2% | 1,066x | 76,8 M |
| F3.1 (este modelo sin el campo) | 57,76 | -6,0% | 1,160x | 76,6 M |
| gpt2-matched (L=8) | 49,81 | +9,0% | 1,000x | 33,7 M |

Detalles adicionales reportados: la PPL asentada es la media de las tres ultimas evaluaciones (54,20, 54,39, 54,22); mejor valor 52,50 en el paso 31.000; final 54,22; evaluaciones consecutivas cerca del final difieren en aproximadamente ±1 PPL. En el paso 3.000: 114,76 para este modelo, frente a 113,52 para G3' y 127,73 para F3.1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 77,2 M de parametros, en precision completa (fp32) serian aproximadamente 0,31 GB de pesos, y en fp16/bf16 aproximadamente 0,15 GB, mas overhead de activaciones para contexto de 512 tokens.
- GPU recomendadas: no disponible; el autor reporta entrenamiento en una sesion de Colab a 1,60 s/paso durante 14,5 horas, lo que sugiere que el entrenamiento cabe en hardware de Colab (GPU consumer o T4).
- Cabe en GPU consumer: si, dado el tamano de 77,2 M de parametros y el repo de 0,6 GB.
- Opciones de despliegue: no disponible; la libreria declarada es PyTorch, sin mencion a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible para inferencia; solo se conoce el tiempo de entrenamiento (1,60 s/paso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OWT val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (XRB-F) | 77,2 M | 512 | 54,27 | CC-BY-4.0 | Hugging Face |
| G3' (con ruta de registros) | 77,4 M | 512 | 52,90 | No disponible | Hugging Face |
| G2 (registros en lugar del campo) | 76,8 M | 512 | 53,12 | No disponible | Hugging Face |
| F3.1 (sin campo) | 76,6 M | 512 | 57,76 | No disponible | Hugging Face |
| gpt2-matched (L=8) | 33,7 M | 512 | 49,81 | No disponible | Hugging Face |

La comparativa relevante es interna a la familia semsimula, ya que no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion explicito: el autor lo describe como instrumento de medida exploratorio para estudiar mecanismos tipo atencion en modelos conservativos, no como arquitectura propuesta.
- Solo ingles: el campo language declara unicamente en.
- Contexto limitado a 512 tokens, insuficiente para tareas de contexto largo.
- Perplexidad superior al brazo gpt2-matched (54,27 frente a 49,81, un 9,0% peor), por lo que no es competitivo en calidad de generacion frente a alternativas mas pequenas.
- El campo de intercambio aporta poco junto a la ruta de registros (0,4%), lo que limita su utilidad como componente independiente.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 77,2 M entrenado con 532 M de tokens, su calidad de generacion es limitada.
- Datos de benchmarks no verificados: el model-index marca la metrica como verified: false.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no esta disenado ni validado para produccion.
- No hay soporte de tool calling, agentes, vision ni audio.
- No se reportan sesgos conocidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Modelo base F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Modelo G3': https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Modelo G2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de costes de eliminacion (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md#n-removal-cost
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
