# ai-ecoverse/kev.js

## Resumen

kev.js es un repositorio de pesos convertidos a ONNX para ejecutar en navegador la familia de modelos de decisión Kev, desarrollada por Jared Palmer. Los modelos originales derivan de la base Qwen3.5 (variantes de 0,8B, 4B y 9B parámetros) y están afinados para responder preguntas de sí/no, de opción múltiple y de valoración con probabilidades calibradas, en lugar de generar texto libre. Este repositorio, publicado por ai-ecoverse, no contiene entrenamiento ni evaluación propios: solo exporta los checkpoints de `jaredpalmer/kev-*` a un formato int8 con activaciones fp32 listo para `onnxruntime-web` con WebGPU.

La relevancia práctica es la ejecución local en el navegador sin servidor: los bundles se dividen en ficheros de 32 MB para servirse desde cualquier CDN o proxy, e incluyen un `manifest.json` con tamaños, tokenizador, cabeza de puntero y la desviación medida frente al modelo original en fp32. Existen variantes con torre de visión (`-vision`) que añaden una entrada `image_embeds` usando la torre Qwen3.5 sin modificar. El tamaño total del repositorio es de 34,0 GB, repartido entre las seis carpetas de variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder transformer (base Qwen3.5) exportado a ONNX sin LM head; cabeza de decisión |
| Parámetros totales | No disponible de forma explícita; las bases son 0,8B, 4B y 9B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 en pesos con activaciones fp32 (variantes `q8` y `q8f32`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (dividido en ficheros de 32 MB) + `manifest.json` |

## Arquitectura y entrenamiento

Los modelos Kev parten de Qwen3.5 Base (0,8B, 4B y 9B) y se afinan mediante LoRA para convertirse en modelos de decisión: responden con probabilidades calibradas a preguntas binarias, de opción múltiple y de rating. La conversión se realiza fusionando el LoRA en fp32 y exportando con el model builder de `onnxruntime-genai` sin la LM head; los embeddings se cuantizan a int8 por fila. La arquitectura concreta de Kev se describe en el artículo "Jev's Architecture Unmasked" y la forma de la API sigue el diseño de System One de TypeSafe.

Las variantes `-vision` conservan el mismo decoder y añaden una entrada `image_embeds` junto con la torre de visión y el patch merger de Qwen3.5 en fp16, sin entrenamiento adicional con Kev. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificación de texto con salida de probabilidad calibrada para preguntas sí/no, opción múltiple y rating.
- Modo `systemOne` con preguntas tipadas (por ejemplo, `type: "noul"`) sobre un estado de texto dado.
- Ejecución en navegador mediante `onnxruntime-web` con backend WebGPU.
- Variantes con visión que aceptan `image_embeds` para entrada de imagen.
- Carga desde CDN con bundles fragmentados en ficheros de 32 MB.
- No disponible: tool calling, agentes, razonamiento multi-paso, modo thinking o audio.

## Casos de uso

- Clasificación de tickets de soporte en el cliente: el modelo evalúa preguntas como "¿este ticket trata de facturación?" y devuelve una probabilidad calibrada, permitiendo enrutar sin enviar datos a un servidor.
- Moderación de contenido en el navegador: preguntas binarias sobre texto introducido por el usuario ejecutadas localmente con WebGPU, sin latencia de red ni coste de API.
- Encuestas y valoraciones in-app: uso del tipo rating para puntuar respuestas o contenidos con probabilidades en lugar de texto generado.
- Filtrado previo en formularios: decidir si un mensaje requiere revisión humana antes de enviarlo, aprovechando la ejecución local y la privacidad.
- Enrutamiento de consultas en aplicaciones web: clasificación de opción múltiple para asignar una consulta a la sección o flujo adecuado.
- Clasificación de imágenes en cliente (variantes `-vision`): decidir si una imagen subida pertenece a una categoría concreta antes de procesarla en backend.
- Prototipado rápido de modelos de decisión: el `manifest.json` con la desviación frente a fp32 permite validar la calidad de la cuantización antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye en `manifest.json` la desviación medida frente al modelo PyTorch fp32 original sobre un conjunto de fixtures, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,80–0,84 GB para `kev-0.8b`, 4,69 GB para `kev-4b` y 8,84 GB para `kev-9b` (tamaños de descarga de los bundles `q8f32`; la variante `q8` de 0,8B ocupa 0,80 GB).
- Variantes de visión: 1,04 GB (`kev-0.8b-vision`), 5,36 GB (`kev-4b-vision`).
- GPU recomendadas: no disponible; la ejecución está pensada para WebGPU en navegador, por lo que depende del soporte WebGPU del navegador y de la GPU del cliente.
- Cabe en GPU de consumo: las variantes de 0,8B son aptas para equipos modestos; las de 4B y 9B requieren GPUs con más memoria y soporte WebGPU.
- Opciones de despliegue: `onnxruntime-web` con WebGPU a través de `@ai-ecoverse/kev.js`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kev.js (este repo) | 0,8B / 4B / 9B (base) | No disponible | ONNX int8 | Apache-2.0 | Hugging Face, ejecución en navegador |
| Qwen3.5 Base | 0,8B / 4B / 9B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Jev (TypeSafe, hosted) | No disponible | No disponible | API | No disponible | Servicio alojado, sin afiliación con este repo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen3.5, hereda los sesgos de la base y del ajuste LoRA, no documentados aquí.
- Riesgo de alucinación: el modelo está diseñado para devolver probabilidades de decisión, no texto libre, lo que reduce el riesgo de generación inventada, pero las probabilidades pueden estar mal calibradas en dominios fuera de distribución.
- Limitaciones de contexto o idioma: no se especifican ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los checkpoints intermedios y de Qwen3.5.
- La cuantización int8 introduce desviación frente al modelo fp32; el `manifest.json` reporta la desviación medida, que debe revisarse antes de producción.
- Las variantes `-vision` usan la torre de visión de Qwen3.5 sin entrenamiento con Kev; la precisión en imágenes está documentada en el README de kev.js.
- El repositorio solo contiene pesos convertidos; no incluye código de entrenamiento ni evaluación propios.
- La ejecución depende del soporte WebGPU del navegador y del dispositivo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/ai-ecoverse/kev.js
- Repositorio kev.js: https://github.com/ai-ecoverse/kev.js
- Repositorio Kev (Jared Palmer): https://github.com/jaredpalmer/kev
- Artículo de arquitectura: https://archerhume.com/posts/jevs-architecture-unmasked
- API System One (TypeSafe): https://docs.typesafe.ai/api
- Qwen en Hugging Face: https://huggingface.co/Qwen
