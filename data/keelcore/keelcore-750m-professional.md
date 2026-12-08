# KeelCore/KeelCore-750M-Professional

## Resumen

KeelCore-750M-Professional es un adaptador LoRA de rango 16 sobre el modelo base Thelivu-750M, un encoder-decoder de 750 millones de parámetros. Lo desarrolla KeelCore (la model card original lo atribuye a Saravanan Arjuna Ravi, autor del modelo base) y su única tarea es reescribir texto en inglés poco cuidado —borradores, mensajes, correos, notas— para convertirlo en escritura profesional clara, corrigiendo ortografía y gramática y ajustando el tono sin alterar el significado. No es un modelo de chat ni sigue instrucciones: solo reescribe el texto que recibe.

El adaptador añade 18,29 millones de parámetros entrenables (el 2,43 % del modelo base) y se distribuye como un archivo de aproximadamente 73 MB, no como un modelo completo. Requiere cargar los pesos congelados de Thelivu-750M para funcionar. Al ser un encoder-decoder, procesa la entrada completa antes de generar, lo que le permite copiar literalmente nombres, URL y rutas de archivo en la salida.

Es relevante para quienes necesitan un paso de reescritura ligero que pueda ejecutarse en CPU o directamente en el navegador mediante ONNX Runtime Web, sin enviar el texto fuera del dispositivo del usuario. El formato de adaptador es propio de Thelivu (no PEFT) y el cargador verifica una huella de los pesos base, rechazando cualquier base que no sea Thelivu-750M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (modelo base Thelivu-750M) con adaptador LoRA de rango 16 |
| Parámetros totales | 750M en el modelo base; 18,29M entrenables en el adaptador (2,43 % del base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; el base se carga en float32 (unos 3 GB de memoria) |
| Idiomas soportados | Inglés (en) |
| Licencia | Thelivu License, Version 1.0 |
| Formato de pesos | `adapter.safetensors` con `adapter_config.json` (formato propio Thelivu, no PEFT); carpeta ONNX para ejecución en navegador |

## Arquitectura y entrenamiento

El adaptador se monta sobre Thelivu-750M, un transformer encoder-decoder de 750 millones de parámetros. La naturaleza encoder-decoder es clave para la tarea: el codificador lee la entrada completa y el decodificador puede copiar fragmentos exactos (nombres propios, URL, rutas como `/etc/app/prod.yaml`) a la salida, algo que un modelo decoder-only tiende a hacer peor en tareas de reescritura con texto literal que debe preservarse.

El adaptador es un LoRA de rango 16 con 18,29 millones de parámetros entrenables, lo que supone el 2,43 % del modelo base. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones de decodificación más allá de los valores por defecto documentados: decodificación greedy, prohibición de repetir cualquier secuencia de 3 tokens y un máximo de 384 tokens nuevos. El código de carga e inferencia vive en el repositorio de GitHub de Thelivu, no en el repositorio del adaptador.

## Capacidades

- Reescritura de texto en inglés: corrige ortografía y gramática, ajusta tono y redacción y conserva el significado original.
- Preservación de texto literal: al ser encoder-decoder, copia nombres, URL y rutas de archivo sin alterarlos.
- Procesamiento por lotes: la función `rephrase()` acepta una lista de textos y devuelve una lista de reescrituras.
- Ejecución en CPU o GPU con PyTorch, y en navegador mediante ONNX Runtime Web.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo de chat: no responde preguntas ni sigue instrucciones contenidas en el texto.
- No genera texto desde cero ni resume documentos largos sin dividirlos previamente.
- Multilingüe: no; solo inglés.

## Casos de uso

- Limpieza de borradores en correo electrónico: el adaptador recibe un mensaje informal y devuelve la misma comunicación con tono profesional, corrigiendo erratas y puntuación, como muestran los ejemplos de la model card ("sorry for late reply…" pasa a "Apologies for the delayed response…").
- Reescritura en el navegador con privacidad: al ejecutarse vía ONNX Runtime Web, el texto del usuario no sale de su máquina, lo que encaja en herramientas internas con requisitos de confidencialidad.
- Normalización de tickets y notas de soporte: convierte descripciones coloquiales de incidencias en texto claro y consistente antes de registrarlas en un sistema de ticketing.
- Pulido de actualizaciones de estado y documentación breve: reescribe notas de proyecto y mensajes de equipo para que sean concisos y correctos gramaticalmente.
- Paso de preprocesado en pipelines de contenido: se integra como etapa previa a la publicación de textos cortos generados por otros sistemas, siempre con revisión humana cuando hay cifras o cláusulas legales.
- Investigación sobre adaptadores pequeños: sirve como punto de partida para estudiar LoRA de bajo rango sobre un modelo base compartido, dado su tamaño reducido y su formato de adaptador abierto.
- Comunicaciones internas sensibles a la forma: mensajes de RR. HH. o avisos internos donde el significado debe mantenerse pero el registro debe ser formal, con verificación humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa unos 73 MB; el modelo base en float32 requiere aproximadamente 3 GB de memoria, según la model card.
- Ejecutable en CPU, sin GPU, para la inferencia del adaptador sobre el base.
- GPU compatibles: no se especifican modelos concretos (A100, H100, RTX 4090 u otros); la documentación solo indica `device="cpu"` o `device="cuda"`.
- Cabe en GPUs de consumo por el tamaño del base (750M en float32, unos 3 GB), aunque no se detallan requisitos de VRAM adicionales.
- Despliegue: PyTorch con las dependencias `torch`, `safetensors`, `sentencepiece`, `pyyaml` y `huggingface_hub`, mediante el código del repositorio Thelivu; también ONNX Runtime Web para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| KeelCore-750M-Professional (Thelivu-750M-Professional) | 750M base + 18,29M adaptador | No disponible | Reescritura profesional en inglés | Thelivu License 1.0 | Adaptador propio + ONNX |
| Thelivu-750M (base) | 750M | No disponible | Generación texto encoder-decoder | Thelivu License 1.0 | safetensors |
| Alternativas de reescritura de propósito general | No disponible | No disponible | Reescribir texto | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo conversacional: no responde preguntas ni obedece instrucciones incluidas en el texto; solo reescribe.
- Solo inglés; cualquier otro idioma queda fuera de su alcance declarado.
- Riesgo de alterar texto que debe permanecer intacto: cláusulas legales, código, configuración y cifras financieras requieren revisión humana, según la propia model card.
- Documentos largos deben dividirse antes de procesarlos; no hay contexto documentado para entradas extensas.
- No genera texto desde cero ni resume.
- El adaptador usa un formato propio (no PEFT) y el cargador rechaza bases distintas de Thelivu-750M mediante verificación de huella, lo que limita su portabilidad a otros frameworks.
- Licencia Thelivu 1.0 (licencia "other"): deben revisarse los términos exactos en el archivo LICENSE antes de cualquier uso comercial.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser una tarea de reescritura con copia literal, el riesgo principal es la modificación no deseada de detalles, no la invención de contenido.
- El repositorio tiene 207 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/KeelCore/KeelCore-750M-Professional
- Modelo base: https://huggingface.co/Thelivu/Thelivu-750M
- Informe técnico: https://saravanan-a-r.github.io/Thelivu/
- Repositorio GitHub: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M-Professional/blob/main/LICENSE
- Perfil del autor: https://www.linkedin.com/in/saravanan-a-r/
