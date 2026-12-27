# lukas-ve/bienenelfe-mini-vision

## Resumen

Bienenelfe-Mini-Vision es un experimento privado de carácter aficionado publicado por el usuario lukas-ve que dota de capacidades visuales al modelo de texto Bienenelfe-Mini-SFT de Aleph Alpha. El repositorio no contiene un modelo completo, sino únicamente los componentes entrenados: un proyector que traduce entre el codificador visual SigLIP 2 y el modelo de lenguaje (2,2 millones de parámetros) y un adaptador LoRA de rango 16 (10,7 millones de parámetros), con un total aproximado de 52 MB.

El modelo permite describir fotografías, responder preguntas breves sobre ellas y dibujar cajas delimitadoras alrededor de personas. Se entrenó en dos fases sobre datos de COCO y VQAv2 siguiendo un esquema típico de adaptación de un LLM a entrada visual mediante proyección más ajuste fino con LoRA.

Es relevante ahora únicamente como referencia educativa o de experimentación: el autor lo etiqueta explícitamente como experimental, no oficial de Aleph Alpha, sin producto asociado, y advierte de que no debe usarse para vigilancia, seguridad ni decisiones sobre personas. El pipeline declarado es object-detection y la arquitectura resultante es un VLM mínimo basado en un LLM existente con un codificador SigLIP 2 congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: LLM Bienenelfe-Mini-SFT + proyector SigLIP 2 + adaptador LoRA |
| Parametros totales | No disponible para el conjunto (los componentes entrenados suman ~12,9 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (projector.pt), adaptador PEFT en safetensors, codigo Python |
| Parametros del proyector | 2,2 millones |
| Rango LoRA | 16 (10,7 millones de parametros) |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft (con transformers 5.27.1 y peft 0.22.0) |

## Arquitectura y entrenamiento

La arquitectura combina tres piezas: un codificador visual SigLIP 2 (congelado, no incluido en el repositorio), un proyector entrenable que transforma las características visuales al espacio de representación del LLM y el modelo Bienenelfe-Mini-SFT con un adaptador LoRA de rango 16 aplicado. La imagen se procesa a una resolución de 224 x 224 píxeles. El script `to_hf_kolibri1.py` convierte Bienenelfe-Mini-SFT para su uso con Transformers, lo que sugiere que el LLM base no es directamente compatible con el formato estándar de Hugging Face.

El entrenamiento se realizó en dos fases documentadas por el autor con notebooks de Colab. La fase 1 ajustó únicamente el proyector durante 1.500 pasos con lotes de 32 imágenes sobre 40.000 fotografías de COCO con leyendas, con un tiempo de 1,9 horas en una sola GPU. La fase 2 ajustó tanto el adaptador LoRA como el proyector durante 2.000 pasos con lotes de 32 imágenes, empleando 38.000 fotos de COCO con cajas de personas y 10.000 imágenes de VQAv2 con preguntas y leyendas, con 9,9 horas de entrenamiento en una sola GPU. No se indica en la información disponible el uso de RLHF, DPO u otras técnicas de alineación posteriores.

## Capacidades

- Descripción de fotografías en inglés mediante leyendas generadas a partir de la imagen.
- Respuesta a preguntas breves sobre el contenido de una imagen (VQA de dominio limitado).
- Detección de personas mediante cajas delimitadoras.
- Detección de presencia o ausencia de personas con alta fiabilidad (98 % en la evaluación realizada).
- Generación de texto a partir de la imagen combinando el LLM base con la entrada visual proyectada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Otras modalidades (audio, vídeo): no disponibles.

## Casos de uso

- Experimentación educativa en adaptación multimodal: permite a un desarrollador o estudiante reproducir el proceso completo de conectar un codificador visual con un LLM mediante proyección y LoRA usando los notebooks de Colab propios del autor, con costes de entrenamiento bajos (1,9 y 9,9 horas en una GPU).
- Prototipado de descripción automática de imágenes en inglés: útil en entornos de laboratorio para generar leyendas cortas sobre fotos y evaluar la viabilidad de un pipeline VLM de bajo coste antes de invertir en un modelo más grande.
- Detección aproximada de personas en imágenes de interior: con un 98 % de acierto en la detección de presencia/ausencia y un 85 % de recuerdo con una sola persona, puede servir como filtro de primera etapa en scripts de clasificación de fotografías personales, siempre que no se use para decisiones sensibles.
- Respuesta a preguntas sencillas sobre imágenes en demostraciones: el modelo responde a preguntas como "¿qué sostiene la mujer?" mediante la opción `--ask` de `predict.py`, adecuado para demos de concepto o trabajos académicos.
- Base para investigación sobre alineación visual-lenguaje: la separación explícita entre proyector (2,2 M parámetros) y adaptador LoRA (10,7 M) facilita estudiar el efecto de cada componente en el rendimiento visual.
- Prueba de compatibilidad y evaluación de pipelines PEFT: el repositorio incluye código de ejecución que permite verificar la integración de PEFT, Transformers y safetensors en flujos de trabajo concretos, útil para auditores técnicos.

## Benchmarks y rendimiento

El autor publica resultados de detección de personas medidos sobre 200 imágenes de COCO val2017 no presentes en entrenamiento, considerando válida una caja si su intersección con la real (IoU) es al menos del 50 %.

| Medida | Resultado |
|---|---|
| Personas reales detectadas (recall) | 66 % (226 de 340) |
| Cajas dibujadas correctas (precision) | 70 % (226 de 325) |
| Acierto sobre si hay alguien en la imagen | 98 % (196 de 200) |
| Deteccion con una persona en la foto | 85 % |
| Deteccion con cuatro o mas personas en la foto | 48 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, VQAv2 oficial) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26 GB de memoria de GPU según el autor; alternativamente, un Mac con 36 GB de memoria unificada.
- GPU recomendadas: no se especifican modelos concretos; el requisito de memoria sugiere GPUs como A100 40 GB, A6000 o RTX 4090 (24 GB quedaría justo y no está confirmado en la información disponible).
- Compatibilidad con GPU de consumo: el requisito de 26 GB queda por encima de una RTX 4090 (24 GB); no se confirma soporte en GPUs de consumo sin la versión cuantizada, que no está disponible.
- Opciones de despliegue: los scripts propios `vlm.py`, `people.py` y `predict.py`, con `transformers==5.27.1` y `peft==0.22.0`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. El propio autor lo describe como un experimento privado y no oficial; no hay referencias a otros VLM del mismo rango de tamaño ni a comparativas frente a modelos de detección de objetos estándar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lukas-ve/bienenelfe-mini-vision | No disponible (componentes: ~12,9 M) | No disponible | Apache 2.0 | Hugging Face |
| Aleph-Alpha/Bienenelfe-Mini-SFT | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cajas delimitadoras se desplazan o se solapan cuando hay grupos de personas y el modelo falla con personas pequeñas, porque procesa la imagen a solo 224 x 224 píxeles.
- El modelo comete errores de conteo y lee mal los letreros.
- Riesgo de alucinación: el LLM base no tiene un mecanismo explícito de verificación y puede inventar detalles al describir fotografías.
- Idioma: solo inglés; no se garantiza cobertura de otros idiomas.
- Sesgos: al estar entrenado sobre COCO y VQAv2, hereda los sesgos de dichos conjuntos de datos, que no se han cuantificado en la información disponible.
- Licencia Apache 2.0 que permite uso comercial, pero el autor advierte explícitamente de que no se use para vigilancia, seguridad ni para tomar decisiones sobre personas.
- Advertencia de compatibilidad: el autor indica que las piezas solo encajan con las versiones exactas listadas en `versions.json` (transformers 5.27.1 y peft 0.22.0), lo que puede romper la reproducción al actualizar dependencias.
- Requiere descarga aparte del modelo base Aleph-Alpha/Bienenelfe-Mini-SFT (revisión 3fb4d70028fb7e77948a24b84f71e0266de871d4) y de SigLIP 2, no incluidos en el repositorio.
- Es un experimento aficionado: no hay garantía de mantenimiento, soporte ni estabilidad de API.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lukas-ve/bienenelfe-mini-vision
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- Notebook de entrenamiento, fase 1 (descripción de fotos): https://colab.research.google.com/drive/1toEoyMdISylccMnFLO0gVKmq2xA22C-S
- Notebook de entrenamiento, fase 2 (detección de personas): https://colab.research.google.com/drive/1KPpr9HsqcJmIiR2nl_xJQWUbkiie-Klo
- Revision especifica del modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT/tree/3fb4d70028fb7e77948a24b84f71e0266de871d4
