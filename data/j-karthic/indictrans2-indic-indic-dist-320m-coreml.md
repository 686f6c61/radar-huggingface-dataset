# j-karthic/indictrans2-indic-indic-dist-320M-CoreML

## Resumen
`j-karthic/indictrans2-indic-indic-dist-320M-CoreML` es una conversion no oficial a Core ML del modelo de traduccion automatica IndicTrans2 Indic-Indic Distilled 320M de AI4Bharat, preparada para inferencia local en plataformas Apple. El modelo original traduce entre las 22 lenguas programadas de la India y no cubre pares con el ingles. La conversion separa el modelo en dos paquetes: un encoder de unos 229 MB y un decoder paso a paso de unos 385 MB, ambos con precision de computo FP16.

La relevancia de esta ficha radica en que permite ejecutar traduccion multilingue indic-indic completamente en dispositivo (macOS 13 o superior, Apple silicon recomendado) sin depender de servicios en la nube, manteniendo la licencia MIT del modelo base. Al ser una conversion de terceros, el rendimiento y las limitaciones heredan las del checkpoint original de 320 M de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2, variante destilada) |
| Parametros totales | 320 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (secuencia dinamica de 1 a 256, batch size 1) |
| Tipos de cuantizacion | FP16 (precision de computo Core ML); opcion de reconversion a float32 |
| Idiomas soportados | 22 lenguas indic: as, bn, brx, doi, gom, gu, hi, kn, ks, mai, ml, mr, mni, ne, or, pa, sa, sat, snd, ta, te, ur |
| Licencia | MIT |
| Formato de pesos | Core ML (`mlpackage`, `mlprogram`, macOS 13) |

## Arquitectura y entrenamiento
El modelo base IndicTrans2 Indic-Indic Distilled 320M es un transformer encoder-decoder destilado de AI4Bharat, disenado especificamente para traduccion entre lenguas indic. La conversion a Core ML mantiene la arquitectura y divide la inferencia en dos grafos: el encoder se ejecuta una vez por frase origen y produce los estados ocultos; el decoder es un modelo de paso sin cache, en el que el script anfitrion alimenta el prefijo objetivo actual y toma el siguiente token mediante decodificacion greedy hasta EOS o hasta `--max-length`.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, tecnicas de destilacion y ajuste) no se documentan en esta ficha de conversion; se remiten a la model card y al repositorio original de AI4Bharat. La conversion emplea `coremltools` con destino `mlprogram`, macOS 13 y precision FP16, y el repositorio incluye `convert_coreml.py` para reconstruir los paquetes desde el checkpoint PyTorch original.

## Capacidades
- Traduccion automatica entre las 22 lenguas programadas de la India (indic-indic), sin pares con el ingles.
- Uso de etiquetas de idioma estilo FLORES (`hin_Deva`, `tam_Taml`, `ben_Beng`, `urd_Arab`, etc.).
- Decodificacion greedy determinista con longitud maxima configurable (`--max-length`).
- Inferencia en dispositivo con Core ML en macOS 13 o superior; unidades de computo configurables (`cpu_only` por defecto, `cpu_and_gpu`, `all`).
- Script de ejemplo `inference_coreml.py` con modo `--compare-pytorch` para verificar la coincidencia de IDs de token frente a PyTorch.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso
- Traduccion offline en aplicaciones macOS: integrar los `mlpackage` en una app nativa para traducir texto entre lenguas indic sin conexion, aprovechando la ejecucion local en Apple silicon.
- Procesamiento de documentos multilingues en dispositivo: traducir lotes de frases de hasta 256 tokens con el script de ejemplo o un bucle propio sobre el encoder/decoder.
- Privacidad de datos en entornos sanitarios o legales: al no requerir nube, permite traducir contenido sensible entre lenguas indic manteniendo los datos en el equipo.
- Herramientas de accesibilidad y educacion: traduccion de materiales entre hindi, tamil, bengali, urdu y otras lenguas para usuarios en macOS.
- Verificacion de paridad numerica: usar `--compare-pytorch` en pipelines de validacion para comprobar que la conversion Core ML reproduce los IDs de token del modelo original.
- Prototipado de traduccion en investigacion: evaluar rapido el modelo destilado de 320 M en portatiles Apple antes de desplegar la version PyTorch en servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio de conversion no incluye cifras de BLEU, chrF ni comparativas; las evaluaciones del modelo base deben consultarse en la model card original de AI4Bharat (datasets referenciados: FLORES-200, IN22-Gen, IN22-Conv).

## Requisitos de hardware
- VRAM/almacenamiento: encoder de aproximadamente 229 MB y decoder de aproximadamente 385 MB en FP16; tamano total del repo 0,6 GB.
- Plataforma: macOS 13 o superior, Apple silicon recomendado; Python 3.10 o superior (3.11 recomendado).
- GPU: no aplica GPU dedicada; se ejecuta sobre CPU y GPU integrada de Apple mediante Core ML (`cpu_only`, `cpu_and_gpu`, `all`).
- Despliegue: Core ML (`coremltools`) con el script `inference_coreml.py`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion es greedy, sin cache, con batch size 1 y secuencias de hasta 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| j-karthic/indictrans2-indic-indic-dist-320M-CoreML | 320 M | 256 tokens | 22 lenguas indic | MIT | Core ML |
| ai4bharat/indictrans2-indic-indic-dist-320M | 320 M | no disponible en esta ficha | 22 lenguas indic | MIT | PyTorch (safetensors/bin) |
| ai4bharat/indictrans2-en-indic-dist-320M | 320 M | no disponible en esta ficha | ingles-indic | no disponible en esta ficha | PyTorch |

La diferencia principal frente al checkpoint original es el formato: Core ML para ejecucion local en Apple frente a PyTorch para servidor. El modelo en-indic cubre pares con ingles, que esta conversion no soporta.

## Limitaciones y advertencias
- Conversion no oficial de terceros; los autores originales no la respaldan.
- Solo traduce entre lenguas indic; no admite ingles como origen ni destino.
- Contexto limitado a 256 tokens y batch size 1, lo que restringe documentos largos.
- Decodificacion greedy sin cache: menor calidad potencial y mayor coste por token que busqueda o cache.
- Riesgo de alucinacion y errores propios de un modelo destilado de 320 M; no se documentan sesgos especificos.
- Requiere macOS 13 o superior; no es portable a Linux ni Windows sin reconversion.
- Los pesos PyTorch originales no se incluyen; para reconvertir o comparar hay que descargarlos del repositorio de AI4Bharat, que puede exigir aceptar terminos.
- Licencia MIT heredada del modelo base; verificar atribucion y copyright de AI4Bharat en usos derivados.

## Enlaces
- Hugging Face: https://huggingface.co/j-karthic/indictrans2-indic-indic-dist-320M-CoreML
- Modelo base: https://huggingface.co/ai4bharat/indictrans2-indic-indic-dist-320M
- README original: https://huggingface.co/ai4bharat/indictrans2-indic-indic-dist-320M/blob/main/README.md
- Repositorio GitHub: https://github.com/AI4Bharat/IndicTrans2
