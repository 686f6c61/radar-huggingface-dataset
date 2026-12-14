# muyleanging/Charik-1

## Resumen

Charik-1 (ចារឹក, "inscribir o grabar texto" en jemer) es un framework y familia de modelos de generacion visual de texto en jemer (Khmer Visual Text Generation, KhmerVTG) publicado por el autor independiente Ing Muyleang bajo licencia Apache 2.0. Su objetivo es renderizar escritura jemer correcta y legible —incluidos subindices apilados `coeng` (`្ត`, `្រ`, `្ម`, `្វ`), vocales previas a la consonante base (`េ`, `ែ`) y diacriticos— dentro de escenas realistas como carteles, rotulos comerciales, posters y portadas de libros. El modelo parte de la columna vertebral congelada de Stable Diffusion 3.5 Medium (2.5B parametros, arquitectura diffusion transformer con flow matching) y anade un adaptador de control tipografico y un LoRA entrenables.

La innovacion central es el tratamiento estructural de la ortografia jemer: un parser de clusters ortograficos normaliza Unicode y agrupa caracteres en silabas atomicas para que los subindices nunca se separen de su consonante base; un renderizador basado en HarfBuzz genera dos mapas de condicionamiento (blueprint de glifos y mapa de foco de diacriticos) que alimentan al adaptador; y una perdida ponderada por diacriticos penaliza con mas fuerza la omision o el desenfoque de subindices y vocales dependientes.

El checkpoint entrenable es muy ligero (~120 MB en bf16: ~4M del `KhmerGlyphControlAdapter` mas ~56M de LoRA con r=32), lo que permite entrenamiento en una sola GPU de 24-80 GB e inferencia en Macs con Apple Silicon (MPS). El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, y el modelo base es `stabilityai/stable-diffusion-3.5-medium`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (SD 3.5 Medium) con flow matching rectificado; adaptador de control tipografico y LoRA sobre backbone congelado |
| Parametros totales | 2.5B (backbone congelado) + ~60M entrenables (~4M adaptador + ~56M LoRA r=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; condicionamiento por prompt y mapas de glifos, no por ventana de tokens) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | jemer (km) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers); checkpoint de ~120 MB en bf16 |

## Arquitectura y entrenamiento

Charik-1 se construye sobre Stable Diffusion 3.5 Medium, un transformer de difusion con flow matching rectificado de 2.5B parametros que permanece congelado. Sobre el se entrenan dos modulos: un `KhmerGlyphControlAdapter` de ~4M parametros que inyecta el condicionamiento estructural de dos canales `[M_g, M_d]` (mapa de glifos jemer conformados y mapa de foco de diacriticos y `coeng`), y un LoRA de rango 32 con ~56M parametros. El pipeline incluye un parser de clusters ortograficos que normaliza Unicode (elimina `U+200B`/`U+200C` y fuerza el orden canonico) y agrupa caracteres en silabas atomicas, y un renderizador HarfBuzz con OpenType `Khmr` que produce el blueprint de glifos, el mapa de foco de diacriticos (gestionando ligaduras base+vocal como `ស+ា → សា`) y metadatos JSON por cluster (cajas delimitadoras, `has_coeng`, `has_diacritic`, `codepoints`).

El entrenamiento usa una perdida ponderada espacialmente `W = 1 + λ·M_d` con λ = 4.0 durante el flow matching, combinada con terminos adicionales de diacriticos y OCR: `L = L_weighted(W) + α·L_diac + β·L_ocr`. Los datos de preentrenamiento son sinteticos (generados con `scripts/generate_dataset.py` a partir de frases jemer reales de `Panhapich/khmer-text-corpus`, mas de 10 fuentes jemer de licencia abierta, fondos reales y deformacion de perspectiva 3D con alineacion a pixel), seguidos de un ajuste fino y benchmark con imagenes reales de rotulos camboyanos del dataset `keosaly/wildkhmerst-dataset`. La resolucion de entrenamiento es 512×512 (MVP) y 1024×1024 (completa).

## Capacidades

- Generacion text-to-image condicionada por prompt en ingles o jemer con renderizado tipografico jemer fiel.
- Renderizado correcto de subindices apilados `coeng` (`្ត`, `្រ`, `្ម`, `្វ`), vocales previas (`េ`, `ែ`) y diacriticos dependientes.
- Soporte de mas de 10 fuentes jemer de licencia abierta (Battambang, Moul, Koulen, Freehand, Bokor, Suwannaphum, Dangrek, Content, Taprom, entre otras).
- Control estructural mediante mapas de glifos y de foco de diacriticos, lo que permite fijar la forma exacta del texto a renderizar.
- Integracion de texto en escenas realistas: rotulos, carteles, posters, portadas de libros y mockups de senaletica.
- Capacidades multilingues limitadas a jemer e ingles (prompt y texto renderizado).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio; es un modelo exclusivamente generativo de imagen.

## Casos de uso

- Diseno de senaletica comercial en jemer: generar mockups de rotulos de tiendas, cafeterias o restaurantes con el texto jemer exacto especificado por el cliente, usando el condicionamiento de glifos para garantizar que los subindices `coeng` no se deformen.
- Preservacion tipografica jemer: producir muestras de fuentes jemer de licencia abierta (Battambang, Moul, Koulen, etc.) en contextos realistas para catalogos, estudios de tipografia o materiales educativos.
- Creacion de posters y portadas de libros: integrar titulos jemer en composiciones visuales con iluminacion y perspectiva realistas, con resolucion recomendada de 1024×1024 para textos densos.
- Prototipado rapido para agencias de diseno en Camboya: iterar variantes de un cartel o etiqueta antes de la produccion final, reduciendo el coste de maquetacion manual del texto jemer.
- Investigacion en generacion visual de texto multilingue (VTG): el framework incluye metricas especificas (Word Accuracy, NED, CLER, `Coeng` Recall, Diacritic Recall, FID, CLIPScore) y scripts de evaluacion y ablacion para comparar variantes con y sin perdida ponderada.
- Material divulgativo y turistico: generar ilustraciones de carteles o paneles informativos en jemer para guias, exposiciones o contenido digital, con control del texto exacto mediante el mapa de glifos.
- Aumento de datos para OCR jemer: sintetizar imagenes rotuladas con texto jemer conocido y metadatos por cluster para entrenar o evaluar sistemas de reconocimiento de texto en escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card define las metricas de evaluacion (Word Accuracy, NED, CLER, `Coeng` Recall, Diacritic Recall, FID y CLIPScore) y proporciona el script `eval_khmervtg.py`, pero no incluye valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al usar el backbone SD 3.5 Medium (2.5B) en bf16, se requiere una GPU con memoria suficiente para el pipeline completo de difusion, y el checkpoint entrenable adicional es de solo ~120 MB.
- GPU recomendadas: el autor indica que el entrenamiento cabe en una sola GPU de 24-80 GB; para inferencia se puede usar el mismo rango, aunque no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no se confirma explicitamente; el autor menciona ejecucion en Macs con Apple Silicon mediante MPS.
- Opciones de despliegue: libreria `diffusers` con `transformers`, `accelerate`, `peft` y `safetensors`; scripts `infer_khmervtg.py` y `train_khmervtg.py` con `accelerate launch`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Charik-1 | 2.5B backbone + ~60M entrenables | 512×512 / 1024×1024 | VTG especifico para jemer sobre SD 3.5 Medium | Apache 2.0 | Hugging Face (0 descargas) |
| Stable Diffusion 3.5 Medium | 2.5B | 512×512 / 1024×1024 | Text-to-image generalista | Stability AI Community License | Ampliamente disponible |
| Otros modelos VTG multilingues | no disponible | no disponible | Renderizado de texto en imagen | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre Charik-1 y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Parrafos jemer largos de varias lineas (mas de 12 clusters por linea a 512×512) pueden perder claridad en los subindices finos; se recomienda 1024×1024 para senaletica densa.
- El modelo esta disenado para diseno creativo, preservacion tipografica jemer, mockups de senaletica e investigacion en VTG multilingue; el autor prohibe explicitamente su uso para falsificar documentos oficiales o identificaciones jemer.
- Idiomas limitados a jemer e ingles; no se documenta soporte para otras lenguas.
- Riesgo de alucinacion tipografica: aunque la perdida ponderada reduce omisiones de diacriticos, no se han publicado tasas de error medidas en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la model card.
- El repositorio figura con 0 descargas y 0 likes, y el checkpoint publicado es de ~120 MB (adaptador y LoRA), por lo que requiere descargar por separado el backbone SD 3.5 Medium y respetar su licencia.
- No se dispone de datos sobre cuantizacion, latencia ni throughput para planificacion de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/Charik-1
- Repositorio GitHub del framework: https://github.com/muyleanging/KhmerVTG
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Dataset de corpus de texto jemer: https://huggingface.co/datasets/Panhapich/khmer-text-corpus
- Dataset de texto en escena jemer real: https://huggingface.co/datasets/keosaly/wildkhmerst-dataset
