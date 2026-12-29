# galinilin/IDPFold2-ema-safetensors

## Resumen

IDPFold2 es un modelo de predicción de ensambles conformacionales para proteínas, desarrollado por Junjie Zhu, S. von Bülow, H. Liu, Kresten Lindorff-Larsen y H. Chen y publicado en *Nature* en 2026. A diferencia de AlphaFold, no predice una única estructura: genera un ensamble de conformaciones para dominios plegados, regiones intrínsecamente desordenadas, proteínas multidominio y complejos, todo con un mismo modelo.

Técnicamente es un transformer no equivariante de estilo AlphaFold3 entrenado mediante *flow matching* (200 pasos de ODE), con bloques feed-forward de mezcla de expertos (1 experto compartido y 5 enrutados, top-2) en 10 capas y aproximadamente 330 millones de parámetros totales (~90 millones activos por token). Toma como entrada embeddings ESM-2 de 650M por residuo y devuelve coordenadas Cα.

Este repositorio no es un modelo nuevo, sino una conversión de formato del checkpoint EMA publicado por los autores en Zenodo (`.pth` pickle) a `safetensors`, una brecha de empaquetado que quedaba pendiente. No se ha reentrenado, cuantizado ni modificado nada: los 794 tensores se copiaron del pickle y se verificó la paridad bit a bit de la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no equivariante estilo AlphaFold3 con bloques feed-forward MoE |
| Parametros totales | 329.433.088 (~330M) |
| Parametros activos | ~90M por token (MoE: 1 compartido + 5 enrutados, top-2) |
| Longitud de contexto | No aplica (secuencia de proteína; representación de pares O(L²), soporta hasta ~800 residuos en T4 para una muestra) |
| Tipos de cuantizacion | No disponible (checkpoint en float32; fp16/autocast no soportado por el código oficial) |
| Idiomas soportados | No disponible (modelo de proteínas, no de lenguaje) |
| Licencia | CC-BY-4.0 (pesos); código upstream MIT |
| Formato de pesos | safetensors (float32, 1,32 GB; 794 tensores) |

## Arquitectura y entrenamiento

IDPFold2 es un transformer no equivariante de estilo AlphaFold3 con 10 capas y bloques feed-forward de mezcla de expertos: un experto compartido y cinco expertos enrutados con enrutamiento top-2, lo que da unos 330M de parámetros totales y ~90M activos por token. La entrada son embeddings precalculados de ESM-2 650M por residuo y la salida son coordenadas Cα `[nsamples, L, 3]` en nanómetros. El entrenamiento se realiza mediante *flow matching* con la receta por defecto de los autores: `nsamples`, `dt=0.005`, 200 pasos, programación logarítmica y flow matching plano.

La innovación principal es que el modelo genera ensambles conformacionales en lugar de una única estructura, abarcando dominios plegados, regiones intrínsecamente desordenadas, proteínas multidominio y complejos desde un mismo checkpoint. La generación es determinista: dos ejecuciones en fp32 con la misma semilla coinciden con un RMSD Cα de 6e-7 Å. La representación de pares O(L²) domina el consumo de memoria GPU. No se dispone de detalles sobre el número de tokens o la composición del dataset de entrenamiento en la información proporcionada.

## Capacidades

- Generación de ensambles conformacionales de proteínas (múltiples muestras por secuencia) en coordenadas Cα.
- Predicción de dominios plegados, regiones intrínsecamente desordenadas y proteínas multidominio.
- Manejo de complejos (el proyecto upstream es la referencia para multímeros y el pipeline completo de benchmarks).
- Distinción entre dominios plegados y constructos desordenados: en el estudio del checkpoint, un dominio plegado (THB_C2, 137 residuos) muestrea compacto (Rg ≈ 20 Å) con núcleo rígido y extremos flexibles, mientras que un constructo de baja complejidad (hnRNPA1, 316 residuos) resulta más expandido (Rg ≈ 28 Å) y aproximadamente el doble de flexible.
- Entrada basada en embeddings ESM-2 650M por residuo.
- Generación determinista con semilla fija (RMSD Cα 6e-7 Å entre ejecuciones en fp32).
- No es un modelo de lenguaje: no tiene tool calling, capacidades multilingües ni generación de texto.

## Casos de uso

- Predicción de ensambles de proteínas desordenadas: muestrear múltiples conformaciones de regiones intrínsecamente desordenadas (por ejemplo hnRNPA1, 316 residuos) para estudiar heterogeneidad conformacional y flexibilidad de cadena.
- Análisis de proteínas multidominio: generar ensambles que capturen el movimiento relativo entre dominios plegados y las regiones conectoras flexibles, útil para caracterizar acoplamientos conformacionales.
- Modelado de complejos proteicos: usar el pipeline upstream para generar ensambles de multímeros y analizar acoplamientos conformacionales en complejos.
- Validación frente a datos experimentales de SAXS/NMR: combinar los ensambles con modelos forward (Pepsi-SAXS, UCBshift, DEERpredict, PALES) para contrastar con datos de SAXS, NMR o DEER.
- Investigación en muestreadores y observables: experimentar con recetas de flow matching (pasos, `dt`, programación) y comparar observables de ensamble derivados de los ensambles generados.
- Estudio computacional en GPUs de consumo: ejecutar el checkpoint en una T4 (15 GB) en fp32 para secuencias de hasta ~800 residuos (una muestra a la vez), con ~4,1 GiB a 137 residuos, 6,2 GiB a 400 y 12,3 GiB a 600.
- Integración en flujos de biología estructural computacional: cargar `model.safetensors` con `safetensors.torch.load_file` en lugar del pickle `.pth` para pipelines que requieren formatos de pesos seguros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que no se reproduce aquí ningún benchmark cuantitativo del paper (PeptoneBench SAXS/NMR, BioEmu free-energy MAE/coverage), ya que requieren modelos forward externos (Pepsi-SAXS, UCBshift, DEERpredict, PALES) y datos de referencia MD/experimentales.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 (T4, 15 GB), ~4,1 GiB a 137 residuos; ~6,2 GiB a 400 residuos; ~12,3 GiB a 600 residuos; ~800 residuos caben de una muestra en una T4.
- La memoria pico la determina la representación de pares O(L²); el tiempo crece acusadamente con la longitud porque cada conformero requiere ~200 forwards del modelo (~200 pasos de ODE).
- GPU: probado en una NVIDIA T4 (15 GB). GPUs de gama alta (A100, H100, RTX 4090) no están verificadas en la información proporcionada, pero por la huella de memoria medida cabría en una RTX 4090 (24 GB) para secuencias largas.
- Cabe en GPU de consumo: sí, una T4 de 15 GB es suficiente hasta ~800 residuos (una muestra). No se indica compatibilidad con otras GPUs de consumo.
- fp16/autocast no está soportado por el código oficial (el scatter de MoE en torch preasigna buffers fp32 y asigna la salida fp16 de autocast); ejecutar en fp32. Este checkpoint es fp32.
- Opciones de despliegue: no es un runtime ni un servicio; requiere el paquete upstream `Junjie-Zhu/IDPFold2` (MIT) con `src/model/protein_transformer.py` (`ProteinTransformerAF3`) y `src/inference.py` (o el notebook Colab de preview de monómeros). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a este dominio). Conexión de pesos vía `huggingface_hub.hf_hub_download` y `safetensors.torch.load_file`.
- Latencia y throughput: no disponibles de forma numérica; se conoce que cada conformero requiere ~200 forwards y que el coste crece fuertemente con la longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/residuos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IDPFold2 (este repo) | ~330M totales, ~90M activos por token | Representación de pares O(L²); ~800 residuos en T4 | No disponible (benchmarks del paper no reproducidos) | CC-BY-4.0 pesos; MIT código | Hugging Face (safetensors, conversión de galinilin) y Zenodo (pickle original) |
| AlphaFold3 (estilo) | no disponible | no disponible | no disponible | no disponible | no disponible |
| ESM-2 650M (entrada de embeddings) | 650M | no aplica (modelo de secuencia) | no disponible | MIT (fair-esm) | no disponible |
| BioEmu | no disponible | no disponible | no disponible (referencia de benchmark citada, sin datos) | no disponible | no disponible |

## Limitaciones y advertencias

- No se reproduce aquí ningún benchmark cuantitativo del paper (PeptoneBench SAXS/NMR, BioEmu free-energy MAE/coverage); requieren modelos forward externos (Pepsi-SAXS, UCBshift, DEERpredict, PALES) y datos de referencia MD/experimentales.
- Un ensamble generado es una predicción del modelo, no verdad experimental; hay que validarlo antes de extraer conclusiones.
- No es un runtime ni un servicio: sigue siendo necesario el paquete upstream `Junjie-Zhu/IDPFold2`. Sin uso clínico.
- fp16/autocast no está soportado por el código liberado y, además, apenas reduciría la memoria pico dominada por la representación de pares en fp32.
- La longitud de secuencia está limitada por la representación O(L²): a partir de ~800 residuos no cabe una muestra en una T4.
- El tiempo de generación crece acusadamente con la longitud (~200 forwards por conformero).
- El hash SHA-256 del `model.safetensors` no es reproducible entre ejecuciones de conversión (el orden de `__metadata__` no está fijado por el escritor), aunque los tensores sean los mismos.
- Licencia CC-BY-4.0 para los pesos: permite uso comercial con atribución; el código upstream es MIT y ESM-2 proviene de `fair-esm` (MIT).
- Sesgos conocidos y restricciones de idioma: no disponibles (no es un modelo de lenguaje).

## Enlaces

- Repositorio Hugging Face (este checkpoint safetensors): https://huggingface.co/galinilin/IDPFold2-ema-safetensors
- Repositorio upstream de código (MIT): https://github.com/Junjie-Zhu/IDPFold2
- Pesos originales en Zenodo (pickle `.pth`): https://zenodo.org/records/18239596
- Perfil del conversor: https://huggingface.co/galinilin
- Paper citado (Nature 2026): Zhu, von Bülow, Liu, Lindorff-Larsen y Chen, *Conformational ensemble prediction for multidomain proteins and complexes*, DOI 10.1038/s41586-026-11440-4
