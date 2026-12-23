# hzjanuary/VietRoute-Doc-Lexical

## Resumen

VietRoute-Doc-Lexical es un modelo de clasificación de texto en vietnamita desarrollado por el usuario hzjanuary, orientado al enrutamiento de documentos OCR hacia seis funciones conocidas, con compuertas adicionales para detectar documentos mixtos y contenido fuera de distribución (OOD). No es un transformer ni un motor OCR: se trata de un clasificador compacto basado en TF-IDF y regresión logística, con tres cabezas de salida, entrenado exclusivamente con ejemplos sintéticos originales.

El repositorio se organiza en versiones: la raíz mantiene los metadatos y pesos de V3, mientras que V4 se distribuye como archivo comprimido independiente con su propio cargador portable y sumas de verificación. V3 prioriza cobertura limpia (96,38% de cobertura aceptada en holdout sintético), mientras que V4 adopta un enfoque conservador de asistencia a revisión, mejorando el rechazo de páginas mixtas (86,88% a 97,50%) y de OOD no relacionado (79,73% a 98,99%) a costa de reducir la cobertura limpia aceptada (95,20% a 91,65%).

Su relevancia es acotada y de investigación: el propio autor advierte que ninguno de los modelos está validado con OCR real, que las métricas provienen de conjuntos sintéticos y que no debe usarse de forma autónoma para calificar trabajos de estudiantes ni para descartar documentos. El tamaño del repositorio es de 0,0 GB según los metadatos de Hugging Face, y el archivo V3 original ocupa 8,18 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF + regresión logística, tres cabezas (seis funciones conocidas, compuerta de mixto, compuerta OOD) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (modelo numérico/JSON portable, sin cuantización declarada) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | archivo ZIP con modelo numérico/JSON y cargador NumPy-only; sin pickle ni joblib |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de red neuronal profunda ni transformer. Según la model card, se compone de tres cabezas sobre una representación TF-IDF: una para clasificar entre seis funciones documentales conocidas, otra para detectar documentos con funciones mixtas y una tercera para rechazar contenido no relacionado (OOD). El entrenamiento se realizó con ejemplos sintéticos originales, sin datos reales de OCR, registros de estudiantes ni documentos privados.

La versión V3 se distribuye como un archivo portable de 8,18 MiB que incluye un cargador basado únicamente en NumPy y un helper TF-IDF compartido, sin artefactos pickle o joblib. La versión V4 añade su propio cargador portable y checksums, con 254 casos de paridad exacta verificados. La inferencia se ejecuta en CPU y devuelve un objeto con suggested_label, accepted, confidence, margin y probabilidades de mixed y OOD. El autor advierte explícitamente que estas puntuaciones no son garantías calibradas.

## Capacidades

- Clasificación de texto vietnamita en seis funciones documentales conocidas.
- Detección de documentos con funciones mixtas mediante compuerta dedicada.
- Rechazo de contenido fuera de distribución (OOD) no relacionado con el dominio.
- Ejecución en CPU sin dependencias pesadas (solo NumPy).
- Cargador portable con verificación de integridad mediante hashes y casos de paridad.
- No es un motor OCR: no realiza reconocimiento de caracteres ni procesamiento de imágenes.
- No es un transformer: no ofrece generación de texto, razonamiento, código ni capacidades conversacionales.

## Casos de uso

- Enrutamiento asistido de documentos OCR en flujos de revisión humana: el modelo sugiere una etiqueta de función documental y marca si la página es mixta o no relacionada, pero siempre como apoyo a un revisor humano, nunca de forma autónoma.
- Investigación académica sobre clasificación de documentos vietnamitas con modelos ligeros en CPU: sirve como línea base reproducible con cargador portable y métricas documentadas en holdout sintético.
- Filtrado previo de páginas no relacionadas en pipelines de digitalización: la compuerta OOD de V3 reporta 100% de rechazo en el conjunto sintético no relacionado, aunque el autor subraya que esto no implica robustez en el mundo real.
- Detección de documentos con funciones mixtas en entornos controlados: V4 mejora el rechazo de páginas mixtas (86,88% a 97,50%) respecto a V3, siendo adecuado para escenarios donde prima la conservación.
- Evaluación comparativa de variantes (V2, V3, V4) en conjuntos sintéticos con estrés de OCR simulado: útil para estudiar el compromiso entre cobertura y precisión en clasificadores ligeros.
- Integración en prototipos de bajo recursos: al requerir solo NumPy y ejecutarse en CPU, puede desplegarse en entornos sin GPU para validar ideas antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Los resultados publicados provienen de un holdout sintético congelado de 1.959 páginas conocidas, 300 páginas mixtas y 287 páginas OOD no relacionadas. V2 y V3 se midieron sobre el mismo conjunto. Los datos de V4 provienen de un holdout sintético nuevo y distinto (1.999 conocidas, 320 mixtas, 296 OOD no relacionadas).

| Metrica | V2 | V3 |
|---|---:|---:|
| Clean forced macro-F1 | 99,04% | 98,64% |
| OCR-stressed forced macro-F1 | 88,23% | 95,50% |
| Clean accepted coverage | 70,70% | 96,38% |
| Clean accepted accuracy | 100,00% | 98,52% |
| Clean accepted-and-correct / all | 70,70% | 94,95% |
| Stressed accepted-and-correct / all | 77,34% | 89,48% |
| Mixed-page rejection | 90,33% | 74,67% |
| Stressed mixed rejection | 78,33% | 67,33% |
| Unrelated OOD rejection | 22,30% | 100,00% |
| Stressed unrelated OOD rejection | 27,87% | 99,30% |

Comparativa V3 a V4 en el holdout sintético nuevo:

| Metrica | V3 | V4 |
|---|---:|---:|
| Mixed rejection | 86,88% | 97,50% |
| Unrelated OOD rejection | 79,73% | 98,99% |
| Stressed forced macro-F1 | 95,27% | 98,38% |
| Clean accepted-and-correct / all | 95,20% | 91,65% |

El autor señala que los errores de examen a formulario bajo estrés de OCR simulado cayeron de 165 a cero en V3, pero que persisten regresiones importantes en detección de mixtos y en F1 de claves de respuesta. No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas sintéticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU y no requiere GPU.
- GPU recomendadas: no aplica; no se declara soporte ni necesidad de GPU.
- Cabe en consumer GPU: no aplica, se ejecuta en CPU.
- Opciones de despliegue: ejecución directa con Python y NumPy mediante el cargador portable incluido en el archivo ZIP (portable_route_v3.py para V3); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El propio autor describe el modelo como un clasificador TF-IDF con regresión logística, no un transformer, por lo que las comparaciones habituales con modelos de lenguaje de gran tamaño no serían pertinentes. No disponible.

## Limitaciones y advertencias

- No validado con OCR real: no se usaron escaneos genuinos, registros de estudiantes ni documentos privados.
- Las métricas provienen exclusivamente de conjuntos sintéticos; el 100% de rechazo OOD en V3 no implica robustez en el mundo real, y el autor advierte que los ejemplos OOD sintéticos eran a menudo fragmentos cortos y conspicuos.
- No debe desplegarse de forma autónoma, ni para calificar trabajos de estudiantes, ni para descartar documentos.
- Uso previsto únicamente como asistencia a revisión humana, con medición previa sobre OCR real etiquetado por humanos y con licencia adecuada.
- Las puntuaciones (confidence, margin, probabilidades) no son garantías calibradas.
- Regresiones conocidas en detección de páginas mixtas y en F1 de claves de respuesta.
- Soporte limitado al idioma vietnamita; no se declaran otros idiomas.
- Licencia MIT: permite uso comercial siempre que se conserve el aviso de copyright y la licencia, aunque las advertencias de uso del autor deben respetarse.
- El repositorio raíz mantiene V3; V4 debe descargarse como archivo versionado independiente para selección explícita.

## Enlaces

- Hugging Face: https://huggingface.co/hzjanuary/VietRoute-Doc-Lexical
- Archivo V4: https://huggingface.co/hzjanuary/VietRoute-Doc-Lexical/resolve/main/VietRoute-Doc-Lexical-v4.zip
- Informe completo V4: https://github.com/hzjanuary/vietroute-doc/blob/main/ROUTE-V4-EXPERIMENT.md
- Investigación V3 (fuente, benchmarks, calibración, limitaciones): https://github.com/hzjanuary/vietroute-doc/blob/main/ROUTE-V3-EXPERIMENT.md
