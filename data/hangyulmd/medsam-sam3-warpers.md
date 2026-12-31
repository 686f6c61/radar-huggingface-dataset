# hangyulmd/medsam-sam3-warpers

## Resumen

Med-PerSAM on SAM 3: 3D warper checkpoints es un repositorio de pesos auxiliares publicado por el usuario `hangyulmd` bajo el identificador `hangyulmd/medsam-sam3-warpers`. No contiene un modelo de lenguaje generativo, sino dos checkpoints de redes de deformacion espacial 3D (denominadas NICE-Trans warpers) entrenadas para una tuberia de segmentacion medica 3D que combina dichos warpers con el modelo de segmentacion `facebook/sam3` sin modificar.

El repositorio resuelve un problema concreto: la segmentacion volumetrica de estructuras anatomicas en TC, donde SAM 3 trabaja de forma nativa sobre imagenes y necesita una correspondencia espacial entre las rebanadas y la referencia. Los warpers aprenden una deformacion no rigida que alinea cada volumen con una plantilla de referencia, de modo que las mascaras propagadas pueden refinarse con la memoria de SAM 3. La model card reporta Dice de 0,827 y 0,893 sobre mascaras deformadas, que suben a 0,899 y 0,941 al aplicar la memoria de SAM 3.

Es relevante ahora porque muestra un patron de extension de SAM 3 a dominios volumetricos mediante modulos entrenados separadamente, sin reentrenar el modelo base. La informacion disponible es muy limitada: el repositorio ocupa 0,0 GB, no tiene descargas ni likes, no declara pipeline ni idiomas y la model card solo documenta el procedimiento de carga y dos resultados de segmentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NICE-Trans warper 3D (deformacion espacial no rigida) sobre un backbone de segmentacion SAM 3 (`facebook/sam3`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D; rejilla de 256 x 256 x 128 vóxeles en los checkpoints documentados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | other |
| Formato de pesos | `state_dict` de PyTorch en archivos `.pt`, con claves `state_dict` y `args` |

## Arquitectura y entrenamiento

Los checkpoints son warpers NICE-Trans 3D entrenados con una configuracion declarada como "round 0, SSIM, lambda_reg 0.65, 100 epochs". Cada warper se entrena para un unico volumen de referencia (`0001`) sobre los volumenes preprocesados por los scripts de preparacion del repositorio `medsam_sam3`. La funcion de perdida documentada combina similitud estructural (SSIM) con un termino de regularizacion con peso `lambda_reg` de 0,65.

Los dos checkpoints disponibles corresponden a DCTPelvic1K CLINIC con el preprocesado `prep256_pad` y a SLIVER07 con el preprocesado `prep`, ambos con rejilla de 256 x 256 x 128 vóxeles. El modelo base de segmentacion es `facebook/sam3` sin modificaciones: la contribucion entrenada es exclusivamente el warper, que alinea el volumen y propaga la mascara de referencia. La model card tambien menciona un refinado posterior con la memoria de SAM 3 configurado con desplazamiento mas-menos 5 y `refine 1`. No se documenta el numero de tokens, la composicion del dataset de entrenamiento ni el uso de RLHF o DPO, que no aplican a este tipo de modulo.

## Capacidades

- Deformacion espacial no rigida 3D de volumenes de TC para alinear cada estudio con un volumen de referencia.
- Propagacion de mascaras de referencia al volumen objetivo antes del refinado.
- Refinado de la mascara propagada mediante la memoria de SAM 3 (`facebook/sam3`), con parametros mas-menos 5 y `refine 1`.
- Segmentacion volumetrica de estructuras en dos dominios documentados: pelvis en CTPelvic1K CLINIC y higado en SLIVER07.
- Carga directa como `state_dict` de PyTorch, con los argumentos de configuracion almacenados en la clave `args`.
- Integracion mediante el script `scripts/download_checkpoints.sh` del repositorio `medsam_sam3`, que coloca los pesos en las rutas esperadas.
- Soporte de tool calling: no aplica.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica.
- Capacidades especiales adicionales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Segmentacion de pelvis en TC dentro de un pipeline de investigacion sobre CTPelvic1K CLINIC: el warper alinea cada estudio con el volumen de referencia y la memoria de SAM 3 refina la mascara, obteniendo un Dice documentado de 0,899 sobre 102 estudios.
- Segmentacion hepatica en SLIVER07 para validacion comparativa: el checkpoint especifico de SLIVER07 produce mascaras deformadas con Dice 0,893 y 0,941 tras el refinado con SAM 3 sobre 19 estudios.
- Prototipado de flujos de segmentacion 3D asistida por modelo fundacional: permite evaluar el enfoque warper mas SAM 3 sin reentrenar el modelo base, usando los pesos publicados y el script de descarga del repositorio.
- Linea base para investigacion en registro deformable: los warpers entrenados con SSIM y regularizacion 0,65 sirven como referencia cuantitativa al comparar metodos alternativos de alineacion en los mismos conjuntos de datos.
- Reproduccion de experimentos: el repositorio publica el estado completo de los pesos y los argumentos de entrenamiento, lo que permite replicar las cifras de Dice reportadas con el mismo preprocesado (`prep256_pad` y `prep`).
- Analisis de sensibilidad al refinado: al separar el warper y la memoria de SAM 3, permite medir por separado la contribucion de la deformacion (Dice 0,827 en pelvis, 0,893 en higado) frente a la del refinado posterior.

## Benchmarks y rendimiento

| Checkpoint | Dataset | Rejilla | Dice de mascara deformada | Dice con memoria de SAM 3 (mas-menos 5, refine 1) | Volumenes evaluados |
|---|---|---|---|---|---|
| `ctpelvic1k_clinic_w3d_pad_ssim_ep100.pt` | CTPelvic1K CLINIC (`prep256_pad`) | 256 x 256 x 128 | 0,827 | 0,899 | 102 |
| `sliver07_w3d_ssim_ep100.pt` | SLIVER07 (`prep`) | 256 x 256 x 128 | 0,893 | 0,941 | 19 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los modelos de lenguaje no aplican a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no publica el numero de parametros de los warpers ni del sistema conjunto.
- GPU recomendadas: no disponible. El sistema requiere ejecutar `facebook/sam3` junto con los warpers sobre volumenes de 256 x 256 x 128 vóxeles, pero no se especifican modelos de GPU probados.
- Cabe en GPU de consumo: no disponible. No hay datos de memoria para confirmarlo.
- Opciones de despliegue: carga en PyTorch como `state_dict`; la integracion se realiza a traves del repositorio `medsam_sam3` y del script `scripts/download_checkpoints.sh`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modulo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto o rejilla | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Med-PerSAM on SAM 3: 3D warpers (`hangyulmd/medsam-sam3-warpers`) | Warper 3D sobre SAM 3 | no disponible | 256 x 256 x 128 | Dice 0,827 / 0,899 en CTPelvic1K CLINIC; 0,893 / 0,941 en SLIVER07 | other | Publicado en Hugging Face |
| `facebook/sam3` | Segmentacion imagen | no disponible | no disponible | no disponible | no disponible | Publicado en Hugging Face; es el modelo base sin modificar |
| Warpers 3D alternativos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Cada warper esta entrenado para un unico volumen de referencia (`0001`) y para el preprocesado concreto de su dataset (`prep256_pad` en CTPelvic1K CLINIC, `prep` en SLIVER07); usar otro preprocesado o dominio no garantiza resultados.
- Los resultados solo cubren dos conjuntos: 102 estudios de pelvis y 19 de higado, por lo que la evidencia estadistica es limitada, especialmente en SLIVER07.
- La licencia se declara como `other` sin texto de licencia en el repositorio, por lo que las condiciones de uso comercial no estan determinadas y deben consultarse con el autor.
- La tarjeta solo documenta resultados de Dice; no hay datos de sesgo, estabilidad en casos fuera de distribucion ni comportamiento en anatomias no representadas en los datasets.
- Riesgo de alucinacion de segmentacion: al propagar mascaras desde una referencia y refinarlas con un modelo fundacional de imagen, pueden aparecer contornos anatomicamente plausibles pero incorrectos en estudios atipicos; se recomienda validacion cualitativa adicional.
- El repositorio ocupa 0,0 GB, no declara pipeline ni idiomas, y no incluye documentacion del codigo de entrenamiento ni de la arquitectura interna de los warpers.
- La dependencia de `facebook/sam3` implica heredar sus propias condiciones de licencia y requisitos computacionales.

## Enlaces

- Hugging Face: https://huggingface.co/hangyulmd/medsam-sam3-warpers
- Modelo base SAM 3: https://huggingface.co/facebook/sam3
- Repositorio `medsam_sam3` (referenciado en la model card): no disponible como URL en la informacion proporcionada
- Paper: no disponible
- Blog o demo: no disponible
