# evanklem2004/sam3d-buildings-lora

## Resumen

SAM3D-Buildings-LoRA es un adaptador LoRA de rango 32 disenado para especializar el modelo base facebook/sam-3d-objects en la reconstruccion de geometria completa de edificios a partir de una unica fotografia a pie de calle. El modelo base, desarrollado por Meta (Facebook Research), es un generador image-to-3D que produce representaciones gaussianas y mallas a partir de una imagen y una mascara; el problema que aborda este LoRA es que el modelo original tiende a reconstruir solo la parte visible del edificio, dejando abiertas las fachadas ocultas, hundiendo los tejados o deformando las proporciones.

El adaptador ha sido entrenado por el autor independiente evanklem2004 sobre 794 modelos 3D de edificios filtrados por licencia, procedentes de Objaverse 1.0 (634) y Objaverse-XL GitHub (160), renderizados desde nivel de calle con cielos CC0 de Poly Haven. El resultado es una mejora medible del 23 % en F1 sobre el modelo base en 64 edificios no vistos durante el entrenamiento, manteniendo intactas las etapas posteriores del pipeline (stage 2 y decodificadores).

Se trata de un adaptador ligero (167 MB en fp32, 41,7 M de parametros) que se aplica mediante una unica llamada `apply_lora()` sobre un pipeline de SAM 3D Objects ya cargado. Es relevante para flujos de reconstruccion arquitectonica, modelado urbano y generacion de activos 3D donde solo se dispone de una vista del edificio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el generador de flujo de estructura dispersa (stage-1) de SAM 3D Objects; adapta todas las capas `nn.Linear` de los 24 bloques de `ss_generator.reverse_fn.backbone` (360 capas) |
| Parametros totales | 41,7 M (solo el adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo image-to-3D, no textual) |
| Tipos de cuantizacion | fp32 para los pesos LoRA; el modelo base admite las cuantizaciones propias de SAM 3D Objects (no especificadas en la informacion disponible) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | SAM License (license: other, license_name: sam-license) |
| Formato de pesos | safetensors (`sam3d-buildings-lora-stage1-r32.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se inserta en el generador de flujo de estructura dispersa (stage-1) de SAM 3D Objects, concretamente en las 360 capas `nn.Linear` de los 24 bloques de `ss_generator.reverse_fn.backbone`. El rango y alpha son ambos 32, lo que da lugar a 41,7 M de parametros entrenables. Las etapas posteriores del pipeline (stage 2 y decodificadores) permanecen sin modificar, por lo que el LoRA es un complemento drop-in que no altera el resto de la arquitectura.

El entrenamiento utilizo 794 modelos de edificios (634 de Objaverse 1.0 con licencia CC-BY y 160 de Objaverse-XL GitHub), renderizados con Blender Cycles desde nivel de calle (ojo a ~1,7 m) sobre cielos CC0 de Poly Haven, con mascara y pointmap metrico. Los objetivos fueron la ocupacion watertight de cada modelo, codificada por el propio encoder de estructura de SAM 3D. La funcion de perdida combina la loss de flow-matching de SAM 3D con una loss de ocupacion (peso 0,5) y Diffusion-DPO sobre fotografias reales aplicado cada tercer paso. El entrenamiento se ejecuto en 9 ciclos, cada uno partiendo del adaptador anterior; el checkpoint publicado corresponde al paso 1.000 del ciclo 9, con learning rate 1e-4 y schedule coseno, sobre una unica GPU de 8 GB (RTX 4070 Laptop). El termino DPO utilizo 39 vistas recortadas de panoramas de Google Street View de edificios reales en Newport News, Virginia (20 de ellas mencionadas en la model card).

## Capacidades

- Generacion image-to-3D de edificios completos a partir de una unica fotografia a pie de calle y una mascara del edificio.
- Reconstruccion de geometria no visible: paredes traseras, tejados, galerias y hastiales que la foto no muestra.
- Generacion de mallas texturizadas (a partir de las gaussianas de SAM 3D) y de geometria sin textura.
- Escalado de la malla al footprint del edificio.
- Integracion drop-in sobre el pipeline de SAM 3D Objects mediante `apply_lora()`, con opcion de fusionar los pesos (`merge=True`) para compilacion.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso; es un modelo puramente de generacion 3D.
- Capacidades multilingues: no aplica (modelo no textual); la model card declara solo ingles como idioma.

## Casos de uso

- Reconstruccion de patrimonio arquitectonico: a partir de una foto historica o de calle de un edificio, generar una malla 3D completa con tejado y fachadas ocultas para catalogacion o documentacion, aprovechando la mejora de recall (0,605 frente a 0,452 del modelo base).
- Modelado urbano y gemelos digitales: generar geometria de edificios individuales desde fotografias de calle para poblar escenas urbanas, ya que el LoRA produce proporciones y ocupacion completas en lugar de solo la cara visible.
- Generacion de activos para videojuegos y simulacion: crear mallas texturizadas de edificios a partir de una sola imagen de referencia, con la posibilidad de hornear la textura desde las gaussianas de SAM 3D.
- Arquitectura y visualizacion: obtener un borrador 3D completo de un edificio existente desde una foto para estudios de masa, reforma o contextualizacion, probando varias semillas y eligiendo la que mejor encaje con el footprint.
- Investigacion en vision 3D: servir como punto de partida o baseline para experimentos de reconstruccion de edificios completos, dado que es un adaptador ligero y facil de aplicar sobre SAM 3D Objects.
- Fotorrealismo y renderizado: exportar la malla a PLY (`output["gs"].save_ply(...)`) para pipelines de renderizado o impresion 3D de maquetas arquitectonicas.

## Benchmarks y rendimiento

Resultados medidos en 64 edificios no vistos durante el entrenamiento, con la proporcion de celdas ocupadas que coinciden dentro de una celda:

| Metrica | SAM 3D base | + este LoRA |
|---|---|---|
| F1 | 0,374 | 0,461 |
| Precision | 0,353 | 0,379 |
| Recall | 0,452 | 0,605 |

La model card indica una mejora de +23 % en F1 sobre SAM 3D base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo image-to-3D.

## Requisitos de hardware

- El adaptador LoRA ocupa 167 MB en fp32; el requisito dominante es el del modelo base SAM 3D Objects, cuyos checkpoints deben descargarse aparte (gated en Hugging Face).
- El entrenamiento del LoRA se realizo en una unica GPU de 8 GB (RTX 4070 Laptop), lo que indica que el adaptador es ligero y puede entrenarse en hardware consumer.
- VRAM de inferencia: no disponible de forma explicita; depende del pipeline completo de SAM 3D Objects y de la configuracion (`compile=False` en el ejemplo de uso).
- GPU recomendadas: no especificadas en la informacion disponible; el ejemplo de uso no fija GPU. El entrenamiento se valido en RTX 4070 Laptop.
- Despliegue: mediante el repositorio oficial de SAM 3D Objects (notebook/`inference.py`), aplicando `apply_lora()` tras cargar el pipeline y antes de la primera generacion. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (64 edificios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM3D-Buildings-LoRA (este) | 41,7 M (adaptador) | no aplica | 0,461 | SAM License | Hugging Face |
| facebook/sam-3d-objects (base) | no disponible | no aplica | 0,374 | SAM License | Hugging Face (gated) |
| Otros adaptadores de edificios para SAM 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de reconstruccion de edificios completos en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo base y el adaptador estan bajo SAM License, con posibles restricciones para uso comercial; debe revisarse el archivo `LICENSE` antes de desplegar en produccion.
- Los resultados varian segun la semilla; la model card recomienda probar varias y conservar la que mejor encaje con el footprint del edificio.
- El adaptador solo modifica la etapa 1 (estructura); la calidad final depende tambien del stage 2 y los decodificadores del modelo base, que no se han reentrenado.
- Los datos de entrenamiento presentan riesgos de licencia: al menos 45 de los 160 modelos de Objaverse-XL GitHub proceden de carpetas de terceros o asset packs (incluidos Synty Studios) y probablemente estan sujetos a los terminos de sus proveedores, segun `CREDITS.md`.
- El termino DPO uso 39 vistas de Google Street View, lo que puede introducir sesgos hacia la apariencia de edificios reales de Newport News, Virginia.
- El modelo esta orientado a edificios; no se ha validado para otras categorias de objetos.
- Riesgo de alucinacion geometrica: las partes no visibles se generan de forma plausible pero no verificada, por lo que no debe usarse como levantamiento metrico sin validacion.
- Idioma declarado: solo ingles; no aplica a tareas multilingues.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/evanklem2004/sam3d-buildings-lora
- Pesos LoRA: https://huggingface.co/evanklem2004/sam3d-buildings-lora/resolve/main/weights/sam3d-buildings-lora-stage1-r32.safetensors
- Modelo base: https://huggingface.co/facebook/sam-3d-objects
- Repositorio SAM 3D Objects: https://github.com/facebookresearch/sam-3d-objects
- Guia de instalacion de SAM 3D Objects: https://github.com/facebookresearch/sam-3d-objects/blob/main/doc/setup.md
- Poly Haven (cielos CC0 usados en el entrenamiento): https://polyhaven.com
- Paper referenciado (arxiv:2511.16624): https://arxiv.org/abs/2511.16624
