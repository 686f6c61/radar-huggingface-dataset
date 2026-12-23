# grazzolini/tuneforge-models

## Resumen

TuneForge model catalog es un repositorio de artefactos de modelos de recuperacion de informacion musical (MIR) y audio, mantenido por el usuario grazzolini para el proyecto TuneForge. No se trata de un unico modelo entrenado por el autor, sino de un catalogo versionado y verificado con checksums que empaqueta conversiones de modelos de terceros en formatos de despliegue concretos: ONNX y ExecuTorch. El autor indica explicitamente que TuneForge no ha entrenado estos modelos.

Las familias incluidas cubren dos tareas principales: reconocimiento de acordes (Crema 0.2.0, exportado a ONNX opset 18 para ONNX Runtime 1.29.0 CPU) y seguimiento de pulsos y tiempos fuertes (Beat This 1.1.0 `small0`, exportado a ExecuTorch PTE en FP32 con XNNPACK). Ademas, el repositorio aloja espejos de pesos upstream de la familia Whisper (de `tiny` a `large-v3`) y una submission ensemble de LV Chordia, lo que lo convierte en un punto de distribucion reproducible para pipelines de audio.

Su relevancia actual radica en el enfoque de cadena de suministro: releases versionados, manifiestos, licencias, ficheros `SHA256SUMS`, credenciales OIDC de corta duracion y atestaciones de procedencia de artefactos. El tamano del repositorio es de 17,1 GB, coherente con la inclusion de multiples variantes de Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (catalogo de modelos de terceros: Crema, Beat This, Whisper, LV Chordia) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (Beat This se distribuye en PTE FP32; Crema en ONNX opset 18) |
| Idiomas soportados | No disponible |
| Licencia | No disponible a nivel de repo; por familia: Crema BSD 2-Clause, Beat This MIT (runtime BSD 3-Clause) |
| Formato de pesos | ONNX (opset 18), ExecuTorch PTE, espejos de pesos upstream (Whisper, LV Chordia) |

## Arquitectura y entrenamiento

El repositorio no documenta arquitecturas propias ni procesos de entrenamiento: agrupa conversiones reproducibles de modelos existentes. Las dos familias con conversion propia son Crema 0.2.0, orientada a reconocimiento de acordes y exportada a ONNX opset 18 para ejecucion en ONNX Runtime 1.29.0 sobre CPU, y Beat This 1.1.0 en la variante `small0`, orientada a beat y downbeat tracking y exportada a ExecuTorch PTE en FP32 con backend XNNPACK (ExecuTorch 1.4.0).

El resto de entradas son espejos de pesos upstream: multiples variantes de Whisper (`tiny`, `tiny.en`, `base`, `base.en`, `small`, `small.en`, `medium`, `medium.en`, `large-v1`, `large-v2`, `large-v3`, `large-v3-turbo`) y una submission ensemble de LV Chordia. Cada familia conserva su model card, manifiesto, licencia y `SHA256SUMS` en la raiz de la familia; en los espejos upstream los metadatos se agrupan bajo `metadata/<variant>/`. No se dispone de datos sobre tokens de entrenamiento, composicion de datasets ni tecnicas de alineacion.

## Capacidades

- Reconocimiento de acordes musicales mediante Crema 0.2.0 en ONNX Runtime CPU.
- Seguimiento de pulsos (beat) y tiempos fuertes (downbeat) mediante Beat This 1.1.0 `small0` en ExecuTorch con XNNPACK.
- Transcripcion de audio y reconocimiento de voz mediante los espejos de Whisper incluidos (`tiny` a `large-v3`, con variantes `.en` y `large-v3-turbo`).
- Estimacion de acordes por ensemble mediante la submission LV Chordia.
- Verificacion de integridad de artefactos mediante checksums SHA-256 y atestaciones de procedencia.
- No disponible: generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes o modo de pensamiento. El catalogo no incluye modelos de lenguaje generativos.

## Casos de uso

- Analisis armonico de grabaciones: usar Crema 0.2.0 sobre ONNX Runtime CPU para extraer la secuencia de acordes de una pista y alimentar herramientas de practica musical o transcripcion.
- Deteccion de tempo y estructura ritmica: emplear Beat This `small0` en PTE para obtener marcas de beat y downbeat en aplicaciones de DJ, sincronizacion o analisis de interpretacion.
- Transcripcion de audio a texto en local: desplegar alguna variante de Whisper del espejo (`small`, `medium` o `large-v3-turbo`) segun el equilibrio entre precision y recursos disponibles.
- Pipeline de anotacion musical a gran escala: combinar Crema y Beat This para etiquetar automaticamente un corpus de audio con acordes y pulsos, con verificacion de integridad por `SHA256SUMS` antes de procesar.
- Integracion en aplicaciones de escritorio o movil: el formato ExecuTorch PTE con XNNPACK permite ejecutar Beat This en dispositivos sin GPU dedicada, aportando el runtime desde la distribucion de la aplicacion.
- Benchmarking de modelos de timing: el espejo Beat This `final0` esta indicado en la documentacion para benchmarks de temporizacion, util para comparar variantes en condiciones controladas.
- Auditoria de cadena de suministro de modelos: usar los manifiestos, licencias, checksums y atestaciones de procedencia para validar artefactos antes de incorporarlos a un producto.
- Reproduccion de conversiones: el repositorio de GitHub de TuneForge models contiene el codigo fuente y las herramientas de conversion reproducibles para regenerar los artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Crema 0.2.0 esta pensado para ONNX Runtime CPU y Beat This `small0` para ExecuTorch con XNNPACK, por lo que no requieren GPU dedicada en su configuracion documentada.
- GPU recomendadas: no disponible; las conversiones documentadas no especifican backend GPU.
- Ejecucion en GPU consumer: no disponible para Crema y Beat This (diseno CPU/edge). Para los espejos de Whisper, los requisitos dependen de la variante elegida (`tiny` a `large-v3`) y no se detallan en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime 1.29.0 (CPU) para Crema; ExecuTorch 1.4.0 con XNNPACK para Beat This PTE; el runtime de Beat This lo aporta la distribucion de la aplicacion.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio completo ocupa 17,1 GB; conviene descargar solo las familias necesarias.

## Comparativa con modelos similares

| Modelo / catalogo | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| TuneForge model catalog | Acordes, beat/downbeat, ASR (espejos) | ONNX, ExecuTorch PTE, pesos upstream | Por familia (BSD 2-Clause, MIT) | Hugging Face y GitHub |
| Crema (upstream) | Reconocimiento de acordes | Pesos originales | BSD 2-Clause | Upstream del proyecto Crema |
| Beat This (upstream) | Beat y downbeat tracking | Pesos originales | MIT | Upstream del proyecto Beat This |
| OpenAI Whisper (upstream) | Reconocimiento de voz | Pesos originales | No disponible en la informacion proporcionada | OpenAI / Hugging Face |

La comparativa se limita a los modelos de origen de cada familia, ya que el catalogo no incluye modelos propios. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por el autor: TuneForge no ha entrenado estos modelos, solo los versiona y convierte.
- Las licencias son por familia (Crema BSD 2-Clause, Beat This MIT con runtime BSD 3-Clause); el resto de familias, incluidos los espejos de Whisper, no tienen licencia indicada en la informacion disponible. Verificar cada model card antes de uso comercial.
- La informacion disponible no detalla parametros, contexto, idiomas ni cuantizaciones; no debe asumirse ningun dato no documentado.
- Los modelos de audio pueden presentar sesgos derivados de sus datasets de entrenamiento originales, no documentados aqui.
- La precision de Crema y Beat This depende de la conversion a ONNX y ExecuTorch; no se han publicado metricas de rendimiento tras la conversion.
- El tamano total de 17,1 GB puede dificultar descargas completas; descargar por familia y verificar con `SHA256SUMS` desde el directorio de la familia.
- El runtime de Beat This PTE no se incluye: la aplicacion debe aportarlo.
- Para los espejos de Whisper, las limitaciones de contexto, idioma y alucinacion son las de los modelos originales de OpenAI, no evaluadas en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/grazzolini/tuneforge-models
- Repositorio TuneForge en GitHub: https://github.com/grazzolini/tuneforge
- Repositorio TuneForge models en GitHub: https://github.com/grazzolini/tuneforge-models
- Model card de Crema: https://huggingface.co/grazzolini/tuneforge-models/blob/main/crema/README.md
- Model card de Beat This: https://huggingface.co/grazzolini/tuneforge-models/blob/main/beat-this/README.md
- Espejo Beat This `small0`: https://huggingface.co/grazzolini/tuneforge-models/blob/main/beat-this/metadata/small0/README.md
- Espejo Beat This `final0`: https://huggingface.co/grazzolini/tuneforge-models/blob/main/beat-this/metadata/final0/README.md
- Espejo Whisper `large-v3-turbo`: https://huggingface.co/grazzolini/tuneforge-models/blob/main/whisper/metadata/large-v3-turbo/README.md
- Espejo LV Chordia ensemble: https://huggingface.co/grazzolini/tuneforge-models/blob/main/lv-chordia/metadata/ensemble/README.md
