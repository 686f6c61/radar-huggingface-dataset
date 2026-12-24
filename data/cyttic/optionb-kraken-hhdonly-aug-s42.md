# cyttic/optionb-kraken-hhdonly-aug-s42

## Resumen

`optionb-kraken-hhdonly-aug-s42` es un modelo de reconocimiento de lineas de texto manuscrito (line recognizer) entrenado con Kraken 7.3 mediante el comando `ketos train` sobre la red VGSL por defecto. Lo publica el usuario `cyttic` y forma parte de una familia de experimentos de comparacion (denominados "Option-B") sobre un conjunto de datos propio de lineas manuscritas llamado HHD. El modelo se entrenó desde cero, sin inicializacion a partir de pesos preexistentes, sobre la particion `cyttic/hhd-optionb-split`.

El objetivo concreto es servir como linea base para un item de revision identificado como "#12". El entrenamiento empleo 3.872 lineas de train, parada temprana sobre 949 lineas de desarrollo (correspondientes al 20% de los escritores de train, con semilla 42) y una evaluacion final unica sobre 955 lineas de test disjuntas tanto en escritores como en parrafos. El resultado reportado es un CER de 0,0729 y un WER de 0,3127 (calculados con jiwer sobre texto sin normalizar).

Es relevante como referencia reproducible de un pipeline completo de OCR historico con Kraken, ya que documenta hiperparametros exactos (batch size 16, data augmentation activada, semilla 42) y la estrategia de particionado por escritor, algo critico en dominios HTR (handwritten text recognition) para evitar fuga de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red VGSL por defecto de Kraken (ketos), reconocedor de lineas de texto manuscrito |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de imagen de linea, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | no disponible (el README no menciona formato; kraken suele usar checkpoints propios) |

## Arquitectura y entrenamiento

El modelo usa la red VGSL (Variable-size Graph Specification Language) por defecto que genera `ketos train`, la herramienta de entrenamiento de Kraken 7.3. Se trata de un modelo de vision para reconocimiento de lineas: recibe una imagen de linea manuscrita recortada y produce la secuencia de transcripcion. No es un transformer de lenguaje ni un modelo multimodal generativo; su salida es la transcripcion de la imagen.

El entrenamiento se realizo **from scratch** (sin transferencia desde otro modelo), con los siguientes datos e hiperparametros: 3.872 lineas de train de `cyttic/hhd-optionb-split`, parada temprana monitorizando 949 lineas de dev (20% de los escritores de train, semilla 42), batch size 16, data augmentation activada (`--augment`) y semilla 42 (ejecucion etiquetada como `kraken_aug_s42`). El conjunto de test consta de 955 lineas, disjuntas en escritores y parrafos respecto a train y dev. No se reportan mecanismos de RLHF, DPO ni decodificacion especulativa; el post-procesado de decodificacion es el propio de Kraken.

## Capacidades

- Reconocimiento/transcripcion de lineas de texto manuscrito a partir de imagenes recortadas de linea.
- Entrenado especificamente sobre el dominio del corpus HHD, por lo que su utilidad fuera de ese dominio no esta validada.
- No dispone de tool calling ni function calling: no es un modelo de lenguaje generativo.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No hay capacidades multilingues documentadas (el campo de idiomas aparece vacio en la model card).
- No hay modo de razonamiento, vision mas alla de la imagen de linea, ni audio.
- La data augmentation durante el entrenamiento le aporta cierta robustez a variaciones de escritura, aunque no se cuantifica.

## Casos de uso

- **Transcripcion de lineas manuscritas del corpus HHD**: el uso directo es pasar lineas recortadas del conjunto HHD por Kraken y obtener transcripciones, ya que el modelo se entreno exactamente sobre esa particion y su rendimiento (CER 0,0729) esta medido en ese dominio.
- **Linea base para experimentos HTR**: sirve para comparar configuraciones alternativas (por ejemplo, `optionb` frente a otros splits o sin augmentation) en la revision item #12, aportando una referencia reproducible con semilla fija.
- **Estudio de sensibilidad a la augmentation**: con `--augment` activado y semilla 42, permite comparar frente a modelos entrenados sin augmentation y con otras semillas para medir varianza.
- **Evaluacion de particionado por escritor**: al usar un split disjunto en escritores y parrafos, el modelo es util para validar pipelines de evaluacion sin fuga de datos en proyectos HTR.
- **Investigacion en OCR de documentos historicos**: como modelo pequeño y de entrenamiento rapido, puede integrarse en experimentos academicos de transcripcion de documentos historicos con Kraken.
- **Reproduccion de pipelines de `ketos`**: documenta una receta completa (batch size, semilla, early stopping, dev) que puede replicarse en otros corpus de lineas.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas de test:

| Metrica | Protocolo | Valor |
|---|---|---|
| CER | jiwer, texto crudo (raw text), 955 lineas de test | 0,0729 |
| WER | jiwer, texto crudo (raw text), 955 lineas de test | 0,3127 |

No se han publicado resultados de benchmarks adicionales (ni comparativas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (no se indica numero de parametros ni tamaño de pesos; el repo de Hugging Face ocupa 0,0 GB, por lo que los pesos parecen no estar subidos alli).
- GPU recomendadas: no disponible. Por la naturaleza de Kraken (red VGSL ligera para line recognition) cabe esperar ejecucion en CPU y en GPUs consumer, pero no hay datos confirmados en la model card.
- `ketos train` con batch size 16 sugiere un entrenamiento ligero, aunque no se indica hardware empleado.
- Opciones de despliegue: inferencia mediante Kraken (`kraken` CLI o libreria Python). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Rendimiento reportado |
|---|---|---|---|---|
| `cyttic/optionb-kraken-hhdonly-aug-s42` | Kraken VGSL line recognizer | no disponible | cc-by-nc-sa-4.0 | CER 0,0729 / WER 0,3127 en test HHD |
| Modelos Kraken preentrenados generales | Kraken VGSL | no disponible | no disponible en la informacion | no disponible |
| Otros experimentos "Option-B" de `cyttic` | Kraken VGSL | no disponible | no disponible | no disponible |

No hay modelos comparables documentados en la informacion suministrada; la comparativa relevante seria frente a otras variantes de la misma familia Option-B, cuyas metricas no constan.

## Limitaciones y advertencias

- **Licencia de uso comercial restringida**: cc-by-nc-sa-4.0 prohibe el uso comercial y obliga a compartir bajo la misma licencia cualquier obra derivada (ShareAlike). Conviene revisar las implicaciones si el modelo se integra en productos.
- **Alcance de dominio muy reducido**: entrenado solo sobre 3.872 lineas del corpus HHD; el rendimiento fuera de ese dominio es desconocido.
- **Riesgo de alucinacion**: como todo modelo de OCR, puede producir transcripciones plausibles pero incorrectas en lineas fuera de distribucion; el WER de 0,3127 en el propio test ya indica una tasa de error de palabra considerable.
- **Idiomas no documentados**: la model card no indica idiomas; no puede asumirse soporte multilingue.
- **Pesos no verificables**: el repo ocupa 0,0 GB, por lo que los pesos pueden no estar disponibles para descarga directa en Hugging Face; habria que consultar al autor respecto al checkpoint de Kraken.
- **Uso como linea base**: el propio autor lo describe como "baseline for review item #12", de modo que su valor es comparativo, no como modelo de produccion.
- **Datos de parametros y arquitectura incompletos**: no se asegura ninguna cifra de tamaño de red ni cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-kraken-hhdonly-aug-s42
- Dataset citado en la model card: `cyttic/hhd-optionb-split` (referencia en el README; no se incluye URL explicita en la informacion proporcionada)
- Kraken (herramienta de entrenamiento `ketos`): no se proporciona URL en la informacion suministrada
