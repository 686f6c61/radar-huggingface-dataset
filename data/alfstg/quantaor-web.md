# alfstg/quantaor-web

## Resumen

`alfstg/quantaor-web` es un repositorio de pesos de modelos de segmentación médica en formato ONNX cifrado, publicados por el autor alfstg para el prototipo web QuantAoR. El prototipo mide la raíz aórtica sobre tomografías computarizadas (TC) con contraste directamente en el navegador. No es un modelo de lenguaje ni un modelo generativo de propósito general: son exportaciones de modelos de TotalSegmentator (Wasserthal et al.) en precisión media (fp16), cifradas con AES-256-GCM.

Los archivos solo pueden descifrarse dentro de la página del prototipo por usuarios a los que el autor haya concedido acceso explícito. El autor indica que no están pensados para ningún otro uso. El repositorio ocupa aproximadamente 0,8 GB e incluye 14 archivos `.onnx.enc` correspondientes a distintos componentes anatómicos (anillo, senos, arteria pulmonar, coronarias, cardiaco y un modelo total a 6 mm).

Su relevancia es acotada: se trata de un artefacto de distribución restringida para una aplicación clínica concreta, no de un modelo abierto reutilizable. Cualquier evaluador debe tener en cuenta que el contenido está cifrado y que la licencia remite a los términos de TotalSegmentator.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes de segmentación derivadas de TotalSegmentator (arquitectura exacta no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión/segmentación) |
| Tipos de cuantización | fp16 (precisión media) en exportación ONNX |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a los términos de TotalSegmentator) |
| Formato de pesos | ONNX cifrado con AES-256-GCM (extensión `.onnx.enc`) |

## Arquitectura y entrenamiento

Los archivos son exportaciones ONNX en fp16 de modelos de TotalSegmentator, un conjunto de redes de segmentación de estructuras anatómicas en imágenes médicas desarrollado por Wasserthal et al. El repositorio incluye variantes específicas por estructura: cinco plegados del anillo (`annulus_f0` a `annulus_f4`), cinco de la arteria pulmonar (`pa_f0` a `pa_f4`), además de `cardiac`, `coronary`, `sinuses` y `total6mm`. El sufijo `f0`–`f4` sugiere un esquema de validación cruzada en cinco particiones, habitual en TotalSegmentator, aunque el autor no detalla el procedimiento de entrenamiento.

No se proporciona información sobre el número de tokens, composición del dataset, técnicas de aumento de datos ni procesos de ajuste fino posteriores. La innovación técnica destacable no está en el modelo en sí, sino en el pipeline de despliegue: exportación a ONNX, cifrado AES-256-GCM (versión de clave 1) y ejecución en el navegador mediante el prototipo QuantAoR, lo que permite inferencia local sin enviar imágenes médicas a un servidor.

## Capacidades

- Segmentación de estructuras anatómicas cardiacas y vasculares en TC con contraste: anillo aórtico, senos de Valsalva, arteria pulmonar y arterias coronarias.
- Segmentación cardíaca general (`cardiac`) y segmentación total a resolución de 6 mm (`total6mm`).
- Ejecución en navegador mediante ONNX, con descifrado en cliente restringido a usuarios autorizados.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general ni audio.

## Casos de uso

- Medición de la raíz aórtica en TC con contraste: el prototipo QuantAoR usa los modelos `annulus`, `sinuses` y `pa` para localizar el plano del anillo aórtico y calcular diámetros, una medición relevante en la planificación de implante valvular aórtico transcatéter (TAVI).
- Segmentación de arterias coronarias: el modelo `coronary` permite extraer el árbol coronario para visualización o cuantificación de calcio en el navegador.
- Segmentación cardíaca completa: el modelo `cardiac` sirve como paso previo para aislar el corazón y orientar los modelos específicos de anillo y senos.
- Segmentación anatómica general a 6 mm: `total6mm` actúa como modelo de referencia o inicialización para localizar estructuras torácicas antes de refinar con los modelos específicos.
- Procesamiento local con privacidad: al ejecutarse en el navegador tras descifrado en cliente, las imágenes no salen del equipo del usuario, lo que encaja en flujos clínicos con requisitos de confidencialidad.
- Prototipado de aplicaciones web de imagen médica: el pipeline ONNX + cifrado sirve como referencia para distribuir modelos restringidos a usuarios con acceso concedido.
- Validación cruzada en investigación: los cinco plegados (`f0`–`f4`) permiten evaluar la variabilidad de la segmentación entre particiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de Dice, precisión ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 0,8 GB en fp16 cifrado, pero no se detalla el tamaño por archivo ni el pico de memoria en inferencia.
- GPU recomendadas: no disponible. Al ejecutarse en navegador mediante ONNX, la inferencia puede usar WebGPU o WASM, pero el autor no especifica requisitos.
- Compatibilidad con GPU de consumo: no confirmada; depende del backend ONNX del navegador y del tamaño de cada modelo.
- Opciones de despliegue: el único despliegue previsto es la página del prototipo QuantAoR; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alfstg/quantaor-web` | Segmentación médica (derivado de TotalSegmentator) | ONNX cifrado AES-256-GCM | other (términos de TotalSegmentator) | Restringida, solo en el prototipo QuantAoR |
| TotalSegmentator (Wasserthal et al.) | Segmentación médica | PyTorch / nnU-Net | Sujeta a sus propios términos | Pública en GitHub |
| Modelos ONNX de segmentación cardíaca (p. ej. exportaciones nnU-Net) | Segmentación médica | ONNX | Variable según autor | Pública según repositorio |

La comparativa directa no está disponible más allá de señalar que este repositorio es una exportación cifrada y restringida de TotalSegmentator, por lo que no es un sustituto abierto de este último.

## Limitaciones y advertencias

- Los pesos están cifrados con AES-256-GCM y solo pueden descifrarse en la página del prototipo por usuarios autorizados; no son utilizables fuera de ese contexto.
- La licencia es `other` y remite a los términos de TotalSegmentator; parte de los modelos exportados requieren licencia, por lo que el uso comercial o clínico debe verificarse con el autor y con los términos originales.
- No se documentan sesgos, dominio de entrenamiento ni rendimiento en poblaciones o equipos distintos de los usados por TotalSegmentator.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de segmentación errónea en imágenes fuera de distribución (contraste deficiente, artefactos, anatomía atípica).
- No hay información sobre idiomas, contexto ni métricas de calidad; cualquier uso clínico requiere validación externa.
- El repositorio tiene 0 descargas y 0 likes, y no se ha actualizado desde su creación; no hay evidencia de mantenimiento.
- El prototipo es una demostración; no debe considerarse un dispositivo médico validado.

## Enlaces

- Hugging Face: https://huggingface.co/alfstg/quantaor-web
- Prototipo QuantAoR: https://alfonsosantiago.me/QuantAoR/
- TotalSegmentator (GitHub): https://github.com/wasserth/TotalSegmentator
