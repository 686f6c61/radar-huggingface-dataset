# ddimmery/wizard-boxer-v2

## Resumen

Wizard Boxer v2 es un clasificador binario de texto disenado para detectar si un fragmento ha sido generado por una IA o escrito por un humano. El modelo original fue desarrollado por Benjamin Recht, y esta version concreta es una conversion no oficial a ONNX realizada por el usuario ddimmery para ejecucion en navegador mediante su herramienta Loupette. No se trata de un modelo generativo, sino de un encoder de clasificacion que devuelve una probabilidad P(AI) entre 0 y 1.

Tecnicamente se apoya en ModernBERT-base de Answer.AI y LightOn como modelo base, sobre el que se ha anadido una cabeza lineal de clasificacion con activacion sigmoide. El pipeline es de tipo text-classification y el idioma soportado es unicamente el ingles. La relevancia actual del modelo radica en su utilidad para filtrar contenido sintetico en plataformas, herramientas editoriales y pipelines de moderacion, si bien el propio autor advierte que esta version ha sido superada por v3, que corrige un atajo aprendido durante el entrenamiento.

El checkpoint no ha sido reentrenado: se parte del fichero `v2_r2_ft.safetensors` publicado en el repositorio original y se convierte a formato ONNX (fp32 y 8 bits) con verificacion numerica de coincidencia con PyTorch hasta 1e-9. El modelo esta pensado para ejecutarse en el navegador o en entornos ligeros, no para servidores de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con cabeza lineal de clasificacion y sigmoide |
| Parametros totales | no disponible (derivado de ModernBERT-base, tamano de repo 0.7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de 300 palabras con stride de 250; textos de mas de 380 palabras se puntuan por ventanas |
| Tipos de cuantizacion | fp32 (`onnx/model.onnx`) y 8 bits (`onnx/model_quantized.onnx`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, safetensors (cabeza de clasificacion), configuracion JSON (`loupette.json`) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-base seguido de mean pooling sobre tokens y una capa lineal con sigmoide que produce P(AI). Antes de la inferencia, el texto se normaliza (NFKC, enmascarado de digitos y limitacion de lineas en blanco). Para textos largos se aplica una estrategia de ventanas de 300 palabras con solapamiento de 250 y se toma la segunda puntuacion mas alta como resultado final.

No se ha reentrenado ningun peso en esta conversion: se parte del checkpoint `v2_r2_ft.safetensors` (SHA-256 `a484f5aa9edda43c17921c9fd5df3982d89bde11a5f44f0b241ad15cd4b951aa`) publicado en la release v0.2.0 del repositorio original. El entrenamiento original se realizo sobre pasajes en ingles de 50 palabras o mas, y los detalles de composicion del dataset, numero de tokens y posible RLHF o DPO no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es la conversion a ONNX con verificacion numerica frente a PyTorch (diferencia maxima de 1e-9 en fp32) y la definicion de puntos de operacion calibrados.

## Capacidades

- Clasificacion binaria de texto: devuelve P(AI) para un fragmento dado.
- Deteccion de texto generado por IA en ingles.
- Puntos de operacion calibrados: `fpr_0.001` = 0.5 (por defecto) y `fpr_0.0001` = 0.99613.
- Procesamiento de textos largos mediante ventanas de 300 palabras con stride de 250.
- Normalizacion previa del texto (NFKC, enmascarado de digitos, limitacion de lineas en blanco).
- Ejecucion en navegador mediante transformers.js y la herramienta Loupette.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multietapa.

## Casos de uso

- Moderacion de contenido en plataformas: integrado en un pipeline de revision, el modelo puntua cada publicacion y aplica el umbral `fpr_0.001` (0.5) para marcar posibles textos generados por IA antes de la revision humana.
- Filtrado de articulos en medios digitales: permite descartar o etiquetar contribuciones sospechosas de ser sinteticas antes de su publicacion, usando el punto de operacion mas estricto (`fpr_0.0001` = 0.99613) cuando se prioriza evitar falsos positivos.
- Deteccion en el navegador: gracias a la conversion ONNX y a Loupette, puede ejecutarse del lado del cliente sin enviar el texto a un servidor, lo que resulta adecuado para extensiones o widgets de verificacion.
- Investigacion academica sobre deteccion de texto IA: sirve como linea base reproducible en ingles, con umbrales calibrados y conversion verificada numericamente frente a PyTorch.
- Analisis de corpus documentales: al procesar textos largos por ventanas, permite puntuar informes o documentos extensos y localizar los fragmentos con mayor probabilidad de ser generados por IA.
- Control de calidad en generacion de contenido asistida: en flujos donde se combina redaccion humana y asistida, el modelo ayuda a auditar que proporcion del texto final es sintetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base es ModernBERT-base; la version fp32 ocupa aproximadamente 0.7 GB en disco y la cuantizada a 8 bits reduce el consumo a la mitad aproximadamente. La VRAM de inferencia es del orden de pocos GB, aunque no se dispone de cifras exactas.
- GPU recomendadas: no disponible. Al ser un encoder pequeno, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se detalla en la informacion.
- Opciones de despliegue: transformers.js (libreria declarada), ONNX Runtime y Loupette para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wizard Boxer v2 (esta conversion) | no disponible (ModernBERT-base) | ventanas de 300 palabras | Deteccion de texto IA | Apache 2.0 | ONNX, transformers.js |
| Wizard Boxer v3 (original) | no disponible | no disponible | Deteccion de texto IA | no disponible | Repositorio original |
| ModernBERT-base | no disponible | no disponible | Encoder general | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Entrenado sobre pasajes de 50 palabras o mas; los textos mas cortos son menos fiables.
- La version v2 esta superada por v3, que corrige un atajo aprendido ("PDF formatting = human", segun el issue #2 del repositorio original).
- La cuantizacion a 8 bits puede desplazar las puntuaciones de forma sustancial; debe usarse fp32 al comparar con umbrales calibrados.
- Es una conversion no oficial, no afiliada ni respaldada por el autor original.
- Riesgo de falsos positivos y negativos inherente a la deteccion de texto IA, especialmente en textos editados o mixtos.
- Los umbrales de operacion proceden de las evaluaciones del autor original; no se han revalidado en esta conversion.
- Licencia Apache 2.0, que permite uso comercial, pero se debe conservar la atribucion y el aviso NOTICE del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ddimmery/wizard-boxer-v2
- Repositorio original de Wizard Boxer: https://github.com/benjamin-recht/wizard-boxer
- Release v0.2.0: https://github.com/benjamin-recht/wizard-boxer/releases/tag/v0.2.0
- Issue #2 del repositorio original: https://github.com/benjamin-recht/wizard-boxer/issues/2
- Herramienta Loupette: https://github.com/ddimmery/loupette
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
