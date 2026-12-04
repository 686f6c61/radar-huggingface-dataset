# fluxora-labs/elan-mt-bt-en-ja-onnx-int8

## Resumen

Elan-mt-bt-en-ja-onnx-int8 es una adaptacion del modelo de traduccion automatica ElanMT-BT-en-ja, desarrollado originalmente por el ELAN MITSUA Project / Abstract Engine, y publicado por fluxora-labs en formato ONNX cuantizado a int8. Su proposito es permitir la traduccion ingles-japones directamente en el navegador mediante Transformers.js y ONNX Runtime, sin necesidad de infraestructura de servidor. Es el modelo de traduccion EN-JA que emplean las aplicaciones de navegador VidLingo.

El modelo base es de arquitectura Marian (seq2seq transformer encoder-decoder), una familia consolidada para traduccion automatica neuronal. Esta version no reentrena los pesos: solo exporta el modelo a ONNX con Optimum y aplica cuantizacion dinamica int8 al encoder y al decoder fusionado, lo que reduce el tamano del repositorio a aproximadamente 0,1 GB y lo hace viable en entornos con recursos limitados.

La relevancia de esta ficha reside en su nicho concreto: traduccion EN-JA de codigo abierto, con licencia CC BY-SA 4.0, optimizada para inferencia en cliente. No esta pensada para traduccion general de alta calidad, sino como componente ligero y desplegable en aplicaciones web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (encoder y decoder fusionado) |
| Idiomas soportados | en, ja |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo base ElanMT-BT-en-ja sigue la arquitectura Marian, un transformer encoder-decoder disenado para traduccion automatica neuronal. La version publicada aqui mantiene esa arquitectura pero se exporta a ONNX mediante Optimum en tres variantes (encoder, decoder y decoder con past, fusionadas) y se cuantiza dinamicamente a int8. El tokenizer.json se reconstruyo a partir del modelo SentencePiece original y del vocab.json en el formato que espera Transformers.js.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card original indica que el modelo se entreno exclusivamente con datos de licencia abierta y retrotraducciones de Wikipedia (back-translations). Los pesos no se reentrenaron en esta adaptacion; la calidad de traduccion es la del modelo original, ligeramente alterada por la cuantizacion.

## Capacidades

- Traduccion de texto de ingles a japones, unidireccional.
- Generacion de texto seq2seq mediante pipeline de traduccion de Transformers.js.
- Ejecucion en navegador con ONNX Runtime Web (dtype q8).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada a los pares en y ja.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Traduccion en el navegador sin servidor: integrar el pipeline de Transformers.js en una web para traducir texto EN-JA en el cliente, evitando enviar datos a un backend y reduciendo costes de infraestructura.
- Aplicaciones de aprendizaje de idiomas: mostrar traducciones al japones de frases en ingles dentro de una interfaz web interactiva, aprovechando la inferencia local.
- Extensiones de navegador: traducir contenido EN-JA al vuelo en paginas web, con el modelo cargado como recurso ONNX empaquetado.
- Prototipado rapido de funciones de traduccion: validar un flujo EN-JA en una demo estatica o aplicacion JAMstack sin desplegar servicios de inferencia.
- Traduccion de subtitulos o textos cortos en aplicaciones de escritorio basadas en web (Electron, Tauri) que usen Transformers.js.
- Educacion y demos tecnicas: ilustrar el flujo de exportacion ONNX y cuantizacion int8 de un modelo Marian en talleres o tutoriales, ya que el repositorio documenta el proceso de conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,1 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no aplica de forma directa; el objetivo es ejecucion en navegador con ONNX Runtime Web (CPU o WebGPU).
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo cuantizado, aunque no se documentan requisitos minimos.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web; tambien puede ejecutarse con ONNX Runtime en servidor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| fluxora-labs/elan-mt-bt-en-ja-onnx-int8 | no disponible | no disponible | en, ja | CC BY-SA 4.0 | ONNX int8 |
| Mitsua/elan-mt-bt-en-ja (base) | no disponible | no disponible | en, ja | CC BY-SA 4.0 | safetensors (no confirmado) |
| Otros modelos de traduccion EN-JA | no disponible | no disponible | en, ja | variable | variable |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Traduccion unidireccional: solo ingles a japones; no traduce JA-EN.
- La cuantizacion int8 altera ligeramente la calidad respecto al modelo original; no se cuantifica el impacto exacto.
- Riesgo de alucinacion y errores de traduccion inherentes a modelos seq2seq de este tamano, especialmente en textos largos o dominio especializado.
- Longitud de contexto no documentada; probablemente limitada, lo que restringe entradas largas.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribucion y compartir bajo la misma licencia las obras derivadas; revisar implicaciones para productos propietarios.
- Requiere mantener la atribucion al ELAN MITSUA Project / Abstract Engine.
- No apta para tareas fuera de traduccion EN-JA (no genera codigo, no razona, no usa herramientas).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fluxora-labs/elan-mt-bt-en-ja-onnx-int8
- Modelo base: https://huggingface.co/Mitsua/elan-mt-bt-en-ja
- Transformers.js: https://github.com/huggingface/transformers.js
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
