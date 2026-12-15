# justin-guth-sima/vjepa-gestures-modalix

## Resumen

El modelo `vjepa-gestures-modalix`, publicado por el usuario `justin-guth-sima`, es un paquete de modelos compilados para el DevKit SiMa.ai Modalix que implementa una demo de reconocimiento de gestos de mano sobre vídeo. Se basa en el codificador de vídeo V-JEPA 2.1 ViT-B de Meta y en una sonda atencional (*attentive probe*) entrenada para clasificar 14 gestos de mano distintos, todo compilado con el compilador de modelos de SiMa.ai para la MLA de Modalix.

El repositorio no contiene pesos en formato estándar de PyTorch o safetensors, sino tres tarballs `.tar.gz` con modelos ya compilados para el acelerador de SiMa.ai, con activaciones en BF16 y pesos en INT8, y con atención flash habilitada (Model SDK 3.0, rama de desarrollo). El modo fusionado acepta 16 fotogramas de 224×224 píxeles y devuelve 14 logits; el modo separado expone el codificador (que produce 1568×768 tokens) y la sonda por separado.

Es relevante porque muestra un caso real de despliegue de un modelo de clasificación de vídeo basado en V-JEPA en hardware de borde, con cuantización INT8 y compilación específica para un acelerador, lo que permite ejecutar reconocimiento de gestos en tiempo real fuera de la nube. El tamaño total del repositorio es de unos 0,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | V-JEPA 2.1 ViT-B (codificador de vídeo) + sonda atencional para clasificación de gestos |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de 16 fotogramas de 224×224 píxeles) |
| Tipos de cuantización | pesos INT8, activaciones BF16 |
| Idiomas soportados | no disponible (modelo de visión, no de texto) |
| Licencia | MIT (V-JEPA 2.1 ViT-B de Meta; la sonda se entrenó con el dataset IPN Hand bajo CC BY 4.0) |
| Formato de pesos | tarballs `.tar.gz` con modelos compilados para MLA de SiMa.ai Modalix (`_mpk.tar.gz`) |

## Arquitectura y entrenamiento

El componente principal es el codificador V-JEPA 2.1 ViT-B de Meta, un modelo de vídeo basado en Vision Transformer con predicción en el espacio de representaciones (V-JEPA), que procesa secuencias de 16 fotogramas de 224×224 píxeles y produce una secuencia de 1568×768 tokens. Sobre esas representaciones se ha entrenado una sonda atencional (*attentive probe*) que clasifica 14 gestos de mano, según la model card, utilizando el dataset IPN Hand de Benitez-Garcia et al. (CC BY 4.0).

Los modelos han sido compilados con el compilador de modelos de SiMa.ai (Model SDK 3.0, rama de desarrollo) para la MLA del DevKit Modalix, con atención flash y cuantización INT8 en pesos y BF16 en activaciones. Se ofrecen dos configuraciones: una fusionada (codificador + sonda en un único modelo) y una separada (codificador y sonda como dos modelos independientes). El script `./demo.py setup` descarga los artefactos desde un commit fijado del repositorio y verifica tamaño y SHA-256 contra un manifiesto. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Clasificación de vídeo: reconoce 14 gestos de mano a partir de secuencias de 16 fotogramas de 224×224 píxeles.
- Codificación de vídeo: el codificador V-JEPA 2.1 ViT-B produce representaciones de 1568×768 tokens que pueden alimentar otras cabezas o sondas.
- Inferencia en hardware de borde: modelos compilados para la MLA de SiMa.ai Modalix con cuantización INT8.
- Modo fusionado y modo separado: permite ejecutar el pipeline completo en un solo modelo o reutilizar el codificador con sondas distintas.
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni modo de razonamiento, al ser un modelo de visión puro.

## Casos de uso

- Control por gestos en dispositivos de borde: el modelo fusionado puede ejecutarse en el DevKit Modalix para interpretar gestos de mano en tiempo real sin conexión a la nube, gracias a su compilación específica para la MLA y a la cuantización INT8.
- Interfaces de usuario sin contacto: integración en paneles, kioscos o equipos industriales donde se requiera interacción mediante gestos, aprovechando la entrada de 16 fotogramas de 224×224 píxeles.
- Robótica y automatización: uso de los gestos reconocidos como señales de control en brazos robóticos o líneas de montaje, con el codificador V-JEPA 2.1 como extractor de características de vídeo.
- Rehabilitación y seguimiento médico: clasificación de gestos de mano para monitorizar ejercicios o terapias, reutilizando la sonda atencional entrenada sobre IPN Hand.
- Investigación en representaciones de vídeo: el modo separado permite usar el codificador V-JEPA 2.1 ViT-B (1568×768 tokens) como extractor de características para entrenar nuevas sondas o cabezas de clasificación.
- Evaluación de hardware de borde: el paquete sirve como referencia para medir latencia y throughput de V-JEPA 2.1 ViT-B compilado en Modalix con INT8 y atención flash.
- Sistemas de accesibilidad: reconocimiento de gestos para personas con discapacidad auditiva o del habla en entornos con poca conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo está compilado para la MLA de SiMa.ai Modalix, no para GPU convencional.
- GPU recomendadas: no aplica; el despliegue previsto es en el DevKit SiMa.ai Modalix.
- Cabe en GPU de consumo: no disponible; los artefactos son binarios compilados para MLA, no pesos estándar.
- Opciones de despliegue: `./demo.py setup` del repositorio descarga y verifica los modelos; se ejecutan en el DevKit Modalix con el Model SDK 3.0 (rama de desarrollo). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vjepa-gestures-modalix | V-JEPA 2.1 ViT-B + sonda, compilado para MLA | 16×224×224 | 14 gestos | MIT (sonda sobre IPN Hand CC BY 4.0) | Repositorio HF con tarballs `.tar.gz` |
| V-JEPA 2.1 ViT-B (Meta) | Codificador de vídeo base | 16×224×224 | sin cabeza de clasificación | MIT | Pesos originales de Meta (no incluidos aquí) |
| Sondas sobre IPN Hand | Sondas atencionales sobre features de vídeo | variables | 14 gestos | CC BY 4.0 (dataset) | No disponible como modelo independiente en esta ficha |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los artefactos están compilados para la MLA de SiMa.ai Modalix con el Model SDK 3.0 (rama de desarrollo); no son pesos portables a GPU ni a otros aceleradores.
- La cuantización INT8 en pesos y BF16 en activaciones puede introducir pérdida de precisión frente al modelo original en punto flotante; no se han publicado métricas de degradación.
- El reconocimiento se limita a 14 gestos de mano definidos por la sonda entrenada sobre IPN Hand; no generaliza a gestos fuera de ese conjunto.
- El dataset IPN Hand está bajo CC BY 4.0, por lo que su uso comercial puede requerir atribución; la licencia MIT del repositorio cubre los artefactos, pero conviene revisar la procedencia de los datos de entrenamiento de la sonda.
- No hay información sobre sesgos, condiciones de iluminación, oclusiones o variabilidad de usuarios; el rendimiento en entornos reales no está documentado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de mantenimiento ni de soporte de la comunidad.
- El script de descarga fija un commit concreto y verifica SHA-256; cualquier cambio en el repositorio o en el SDK puede romper la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/justin-guth-sima/vjepa-gestures-modalix
- Dataset IPN Hand: https://gibranbenitez.github.io/IPN_Hand/
- SiMa.ai Modalix DevKit: no disponible en la información proporcionada
- V-JEPA 2.1 (Meta): no disponible en la información proporcionada
