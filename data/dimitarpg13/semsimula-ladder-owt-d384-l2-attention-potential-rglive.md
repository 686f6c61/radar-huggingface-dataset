# dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive

## Resumen

`semsimula-ladder-owt-d384-l2-attention-potential-rglive` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto semsimula. No es un transformer convencional: se presenta como un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, sin bloque de atención clásico, entrenado sobre OpenWebText con un presupuesto de tokens emparejado con otros brazos del estudio. La etiqueta `d384-l2` indica una anchura de representación de 384 y dos capas.

El modelo es una sonda de "Generación 2" dentro de un estudio escalonado ("ladder study") pre-registrado. Su interés no reside en su rendimiento absoluto, sino en el mecanismo que aísla: respecto a su modelo padre (`attention_potential`), mantiene un pase hacia delante bit a bit idéntico y solo activa el gradiente del campo de intercambio, lo que reduce la perplejidad de validación de 80,90 a 61,11 (−24,5 %). Es, por tanto, evidencia experimental sobre "gradient starvation" en campos conservativos, más que un modelo listo para producción.

Con 0,6 GB de repositorio, licencia CC-BY-4.0, idioma inglés y una perplejidad de validación de 61,11 en OpenWebText (bloque 512), el modelo está orientado a reproducibilidad de investigación y ablaciones de mecanismo, no a despliegues de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin bloque de atención; campo de intercambio como potencial escalar con mecánica lagrangiana (etiquetas: conservative-language-model, energy-based-model, physics-informed, fock-space, parflm, virtual-registers, reverse-channel) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las evaluaciones se realizan con bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`library_name: pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura se describe como un modelo de lenguaje conservativo ("conservative language model") en el que el campo de intercambio actúa como un potencial escalar y la dinámica se formula con mecánica lagrangiana. El modelo no emplea un bloque de atención al uso: las etiquetas mencionan `non-transformer`, `no-attention-block`, `conservative-attention`, `fock-space`, `parflm`, `virtual-registers` y `reverse-channel`. La anchura es de 384 y la profundidad de 2 capas (`d384-l2`).

El entrenamiento se realiza sobre `Skylion007/openwebtext` con un presupuesto de tokens emparejado ("matched-token-budget") respecto a los demás brazos del estudio. La innovación concreta de esta sonda es la ruta de gradiente: en el modelo padre, el campo de intercambio se calculaba con las ponderaciones de atención y los estados fuente "detached", de modo que la fuerza no podía enviar gradiente a ningún estado oculto. Aquí la misma fuerza se escribe explícitamente sobre tensores vivos (`relax_grad_path='live'` en `model_parf_multixi.py`), de forma que el pase hacia delante no cambia pero el backward alcanza cada token a través de queries, keys y values. El autor documenta una comprobación offline sobre el checkpoint del padre (`gradient_path_check_output.txt`) que verifica que el forward es idéntico y que el gradiente fuente se abre. No se indica en la información disponible el número total de tokens de entrenamiento, la composición del dataset más allá de OpenWebText, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés (`pipeline_tag: text-generation`).
- Modelado de lenguaje autorregresivo evaluado por perplejidad en OpenWebText.
- Investigación de mecanismos: ablaciones de conservatividad, rutas de gradiente, "gradient-path probe" y estudio escalonado pre-registrado.
- Sondas de dinámica interna: inercia (caída de PPL al reiniciar la velocidad), refinamiento a temperatura fija, deflexión respecto a la geodésica amortiguada Vθ, gate efectivo del canal inverso y ω·dt mediano.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.

## Casos de uso

- Reproducción de ablaciones de mecanismo: el modelo sirve para replicar la comparación entre campo de intercambio con gradiente "detached" (padre, PPL 80,90) y "live" (esta sonda, PPL 61,11) manteniendo el forward idéntico, lo que permite atribuir la mejora exclusivamente a la ruta de gradiente.
- Estudio de "gradient starvation": útil para investigar cómo un campo conservativo con fuentes desconectadas del grafo de gradiente degrada el entrenamiento, y para validar la corrección de reescribir la fuerza sobre tensores vivos.
- Investigación en modelos de energía y física informada: el modelo encaja en líneas de trabajo que formulan el lenguaje como sistema dinámico con potencial escalar, mecánica lagrangiana y canales de intercambio, y permite comparar esas formulaciones con un transformer emparejado en tokens.
- Análisis de dinámica interna con sondas pre-registradas: las lecturas de inercia (+32,66 en esta sonda frente a +18,80 en el padre), deflexión R(geo) (1,144 frente a 1,274) y gate del canal inverso (0,034 frente a 0,024) sirven para estudiar cómo la ruta de gradiente cambia el uso de la velocidad y del canal inverso.
- Validación de protocolos de pre-registro: el autor fijó antes de la extensión del run un rango de 63–72 con punto 67, y el resultado real fue 61,11, lo que convierte al modelo en un caso de estudio sobre calibración de predicciones en experimentos de arquitectura.
- Referencia para comparaciones de conservatividad controlada: al ser bit a bit idéntico en forward a su padre, permite aislar el efecto de la conservatividad frente a la señal de entrenamiento en comparaciones con el brazo no conservativo (`attention`, PPL 63,51) y con el brazo sin campo de intercambio (`no-exchange`, PPL 66,98).
- Docencia y divulgación técnica: el modelo y sus resultados ilustran de forma concreta la diferencia entre cambiar el valor de una función y cambiar su derivada, con cifras verificables de perplejidad.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`):

| Modelo | Gradiente del campo de intercambio | PPL de validación (OpenWebText, bloque 512) | vs GPT-2 |
|---|---|---:|---:|
| `attention_potential` (padre) | detached | 80,90 | 1,624× |
| **esta sonda** | **live** | **61,11** | **1,227×** |
| `attention` (campo no conservativo) | live | 63,51 | 1,275× |
| `no-exchange` (sin campo de intercambio) | n/a | 66,98 | 1,345× |
| `gpt2-matched` | n/a | 49,81 | 1,000× |

Notas del autor sobre el resultado:

- Mejora del 24,5 % frente a su padre con un cambio que deja idénticos todos los valores del forward.
- Mejor valor 59,09 en el paso 31.000; valor final 61,06.
- En el paso 3.000 (la sonda tal como se ejecutó por primera vez): 133,74 frente a 148,99 del padre (−10,2 %).
- Pre-registro del run completo: rango 63–72, punto 67 (congelado el 2026-09-29 en torno al paso 1.300); el resultado real fue 61,11.
- Salud del run: 0 watchdog, 0 picos, 0,8 % de clip-hit (5 de 649 pasos registrados, norma máxima 1,12) frente al 29,2 % del brazo `attention`; monitor de fuga SCAF limpio en las siete auditorías (5k a 30k, y 32,5k).

Lecturas de sonda de este checkpoint frente a su padre (misma arquitectura y mismos tokens):

| Lectura | Padre | Esta sonda |
|---|---:|---:|
| Inercia: subida de PPL al reiniciar la velocidad (6b-7, gate 1) | +18,80 | +32,66 |
| Refinamiento a T fija (6b-7, gate 3) | maps | maps |
| Deflexión respecto a la geodésica Vθ amortiguada, R(geo) (6b-9) | 1,274 | 1,144 |
| Deflexión con el canal inverso eliminado, cons+LN (6b-9) | 1,021 | 0,877 |
| Gate efectivo del canal inverso (6b-9) | 0,024 | 0,034 |
| ω·dt mediano, extremo (6b-13) | no ejecutado | 1,784 (44 % por encima de 2) |

El autor advierte que estas lecturas no son comparables con los valores E1 de otros brazos, que llevan potenciales distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,6 GB, lo que da una cota superior aproximada del peso de los checkpoints, pero no se detalla el número de parámetros ni el desglose entre pesos y otros artefactos.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; no se publican requisitos ni mediciones de memoria.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería declarada es `pytorch` y el autor menciona una celda de Colab (`colab_fock_cfc_baoab_lowrank_depth_lad...`) como parte de la reproducción, lo que sugiere ejecución en notebook.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| `semsimula-ladder-owt-d384-l2-attention-potential-rglive` (esta sonda) | Conservativa, sin bloque de atención, d384-l2 | no disponible | 61,11 | CC-BY-4.0 | Hugging Face, 87 descargas, 0 likes |
| `semsimula-ladder-owt-d384-l2-attention-potential` (padre) | Conservativa, campo de intercambio detached | no disponible | 80,90 | no disponible en la información | Hugging Face |
| `semsimula-ladder-owt-d384-l2-attention` (campo no conservativo) | Campo no conservativo, gradiente live | no disponible | 63,51 | no disponible en la información | Hugging Face |
| `semsimula-ladder-owt-d384-l2-gpt2-matched` | Transformer emparejado en tokens | no disponible | 49,81 | no disponible en la información | Hugging Face |
| `semsimula-ladder-live-owt-d384-l2-attention-potential` (Gen 3) | Conservativa con RELAX_GRAD_PATH, VPHI_GRAD_PATH y XI_GRAD_PATH en "live" | no disponible | 54,21 | no disponible en la información | Hugging Face |

Todos los comparadores pertenecen al mismo estudio y comparten presupuesto de tokens, por lo que la comparación es homogénea. Frente a modelos de lenguaje generalistas de propósito comercial no hay datos comparables en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de propósito general ni está pensado para producción; sus etiquetas incluyen `research`, `mechanism-ablation` y `ladder-study`.
- Solo inglés: el campo `language` declara únicamente `en`; no hay datos de rendimiento en otros idiomas.
- Perplejidad alta en términos absolutos: 61,11 frente a 49,81 del brazo `gpt2-matched` emparejado en tokens (1,227× peor), de modo que no compite con transformers de tamaño similar.
- Riesgo de alucinación: no evaluado en la información disponible; no hay benchmarks de generación, razonamiento, código ni matemáticas.
- Sesgos: no documentados; el entrenamiento sobre OpenWebText hereda los sesgos del corpus, pero el autor no publica análisis al respecto.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es un artefacto experimental sin garantías de calidad.
- Caveats de producción: no se documentan requisitos de hardware, formatos de cuantización, contexto máximo ni integraciones de servido; la reproducibilidad depende de código y notebooks del autor (`model_parf_multixi.py`, celda de Colab).
- Advertencia del propio autor: esta sonda no es un brazo del ladder, sino una sonda de Generación 2; las lecturas de sonda no son comparables con los valores E1 de otros brazos porque llevan potenciales distintos. Además, la banda [3,3, 4,2] de la sonda 6b-13 estaba pre-registrada para el brazo sin campo de intercambio y no aplica a esta sonda.
- Resultados no verificados: el benchmark de perplejidad figura con `verified: false` en el model-index.
- El pre-registro falló por el lado bueno (rango 63–72, punto 67, real 61,11), lo que debe tenerse en cuenta al interpretar la calibración de las predicciones del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Modelo padre (`attention_potential`): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo no conservativo (`attention`): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo sin campo de intercambio (`no-exchange`): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo emparejado con GPT-2 (`gpt2-matched`): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Contrapartida de Generación 3 (todo "live"): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Comprobación de ruta de gradiente (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/results/cfc_baoab_owt_xi5long_topk16_dt32da16_mh4_aniso_dcvt5x8_vtjoint_cgqk_L2probe_ob_untied_wsd_e5c_plgate_rep0.05_fockreg0.005_g0.1_baoab_cfc_lowrank_idt4_lr0p0012_attnpot/gradient_path_check_output.txt
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
