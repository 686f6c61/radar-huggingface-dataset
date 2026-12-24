# Jasung6/gecko-morph-apk

## Resumen

Gecko Morph APK (v2.0.1) es un repositorio de Hugging Face que no contiene un modelo de IA en formato de pesos, sino una aplicación Android empaquetada (APK y AAB) para el reconocimiento de morfos de gecko crestado. La desarrolla el usuario Jasung6 y el paquete incluye un modelo ONNX fp32 de 40 clases de morfo que se ejecuta en el dispositivo, junto con gestión offline de ejemplares (SQLite), una calculadora de morfos y un glosario de 60 términos.

La relevancia de este repositorio radica en que muestra un caso real de distribución de modelos de visión mediante aplicaciones móviles: un clasificador de 40 clases, entrenado en un rango de versiones privadas (v10 a v14), que se integra en una app con inferencia local y sin conexión. El binario APK ocupa 153.078.704 bytes (aproximadamente 146,0 MiB) y el repositorio completo 1,8 GB.

Es importante señalar que la model card está redactada en coreano, que el pipeline y la licencia no están declarados y que los pesos originales del modelo no están publicados: se encuentran en repositorios privados. Por tanto, la mayor parte de las especificaciones técnicas del modelo subyacente no están disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se describe un modelo ONNX fp32 para clasificación de 40 clases de morfo; la arquitectura de red no se detalla) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantizacion | fp32 (ONNX; no se mencionan otros formatos) |
| Idiomas soportados | No disponibles (la interfaz de la app está en coreano; no hay datos sobre idiomas del modelo) |
| Licencia | No disponible |
| Formato de pesos | ONNX (fp32), empaquetado dentro de APK/AAB; no se publican pesos sueltos |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo de IA. Lo único que indica es que se trata de un modelo ONNX en precisión fp32 que clasifica 40 morfos y que funciona en el dispositivo ("온디바이스 판독"), con un modo de inferencia que combina tres fotos en un ensemble multivista. El modelo se distribuye embebido en el APK y no se publica como artefacto independiente.

No se informa del número de parámetros, del volumen de datos de entrenamiento, de la composición del dataset ni de si se aplicó RLHF, DPO u otra técnica de ajuste. La model card menciona que los repositorios de origen (`Jasung6/gecko-morph-v10` a `Jasung6/gecko-morph-v14`) son privados y que este repositorio público no contiene pesos, código fuente ni claves de firma. Tampoco hay innovaciones técnicas documentadas más allá de la ejecución ONNX local y del ensemble de tres vistas.

## Capacidades

- Clasificación de imágenes: identificación de 40 morfos de gecko crestado a partir de fotos.
- Ensemble multivista: combinación de tres imágenes (dorso, costado, cola, etc.) para mejorar la lectura.
- Inferencia en el dispositivo con ONNX fp32, sin conexión a internet.
- Gestión offline de ejemplares mediante SQLite (registro y seguimiento de individuos).
- Calculadora de morfos orientada a principiantes.
- Glosario de 60 términos.
- Cálculo automático de suplemento proporcional al peso: referencia de 1/20 del peso, con presets de 1/25, 1/20 y 1/15, y visualización de "aproximadamente X,X ml".
- Interfaz en coreano con renovación visual "Feedle Light" en cuatro pestañas.
- No hay soporte de tool calling, agentes, razonamiento multi-paso, visión general más allá de la tarea de clasificación, audio ni modo de razonamiento.

## Casos de uso

- Identificación de morfos por aficionados: el usuario hace tres fotos de su gecko y la app devuelve la clasificación entre 40 morfos, con inferencia local que evita subir fotos a un servidor.
- Criadores con colecciones grandes: el registro offline en SQLite permite asociar cada lectura de morfo a un ejemplar concreto y consultar su historial sin conexión.
- Cálculo de ración de suplemento: a partir del peso registrado, la app calcula la dosis aproximada según la proporción elegida (1/25, 1/20 o 1/15) y la guarda por ejemplar.
- Soporte educativo para principiantes: la calculadora de morfos y el glosario de 60 términos sirven como material de consulta para nuevos aficionados.
- Distribución de modelos de visión en móvil: útil como referencia técnica para equipos que quieran empaquetar un ONNX de clasificación dentro de una app Android con firmas y versionado (v2.0.1, versionCode 15).
- Pruebas de pipelines de despliegue Android: el repositorio incluye tanto APK directo como AAB para Play Store, con hash SHA-256 verificable, lo que permite auditar la integridad de la distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de precisión, exactitud por clase, latencia ni consumo de memoria del modelo ONNX.

## Requisitos de hardware

- Dispositivo: Android 7.0 (API 24) o superior con arquitectura arm64-v8a.
- VRAM: no disponible; se ejecuta en el dispositivo con ONNX fp32, pero no se especifica el uso de memoria del modelo.
- GPU: no disponible; la model card no indica si la inferencia usa GPU, NPU o CPU.
- No es aplicable a GPUs de servidor (A100, H100, RTX 4090), ya que el modelo se distribuye integrado en una app Android.
- Opciones de despliegue: instalación directa del APK o publicación del AAB en Play Store; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del paquete: 153.078.704 bytes (aproximadamente 146,0 MiB); repositorio completo de 1,8 GB.
- SHA-256 del APK: `67bbdb6b5afd5f562ee2df3dae5fb2637cc1ffb354e531563842269fbbde894e`.

## Comparativa con modelos similares

No disponible. No se han encontrado modelos comparables en la información proporcionada, y los datos del modelo subyacente (parámetros, contexto, licencia) no están publicados, por lo que no es posible comparar con alternativas.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo cubre clasificación de 40 morfos de gecko crestado y tareas auxiliares de la app.
- Los pesos del modelo, el código fuente y las claves de firma no están en el repositorio público; los repositorios de origen son privados, lo que impide auditar o reproducir el modelo.
- Licencia no declarada: no hay autorización explícita para uso comercial, redistribución ni modificación. Conviene contactar con el autor antes de reutilizar el APK o el modelo.
- Idiomas no declarados: la interfaz está en coreano; no hay datos sobre el soporte de otros idiomas.
- Riesgo de clasificación errónea: al ser un clasificador de 40 clases sobre fotos, la precisión depende de la calidad y el ángulo de las imágenes; no se publican métricas de exactitud.
- Dependencia de la app: el modelo no se puede usar fuera del contenedor Android sin extraerlo del APK, lo que puede plantear dudas legales y técnicas.
- Contiene AdMob (identificadores de anuncios reales según la model card), por lo que hay implicaciones de privacidad y monetización.
- El enlace de GitHub Pages puede apuntar a una versión anterior del APK; conviene usar el enlace directo de Hugging Face.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de uso o mantenimiento comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jasung6/gecko-morph-apk
- Descarga directa del APK: https://huggingface.co/Jasung6/gecko-morph-apk/resolve/main/gecko-morph.apk?download=true
- Política de privacidad: https://leeeee9.github.io/gecko-ranking/privacy-gecko-morph.html
- Instagram de Feeding & Care: https://www.instagram.com/feedingncare/
- Enlace alternativo (puede apuntar a una versión anterior): https://leeeee9.github.io/gecko-ranking/gecko-morph.apk
